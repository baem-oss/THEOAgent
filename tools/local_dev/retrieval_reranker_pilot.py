"""AP-RE-05: offline cross-encoder pilot on frozen normalized BM25-30 + E5-10."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import time

from retrieval_benchmark import QUERIES, load_corpus, validate_gold, metrics
from retrieval_hybrid_pilot import BM25, CORPUS_SHA, GOLD_SHA, load_dense, fuse
from retrieval_candidates_pilot import normalize, recall, gold_ranks

ADAPTER = Path("/app/app/retrieval/reranker.py")
ADAPTER_BLOB = "3f11dea92ac58bc1097dcf1d4758eeee70f1f796"
MODEL = Path("/app/models/msmarco-MiniLM-L6-en-de-v1")
LIMIT = 256


def supported_limit(config, tokenizer_limit):
    capacity = int(config["max_position_embeddings"])
    family = config["model_type"]
    if family in ("roberta", "xlm-roberta"):
        capacity -= int(config["pad_token_id"]) + 1
    elif family != "bert":
        raise ValueError("Unverified position scheme: " + family)
    return min(capacity, int(tokenizer_limit))


def rank_scores(ids, scores):
    if len(ids) != len(scores) or len(set(ids)) != len(ids):
        raise ValueError("Invalid candidate/score counts")
    if not all(math.isfinite(float(s)) for s in scores):
        raise ValueError("Nonfinite reranker score")
    return [cid for cid, _ in sorted(zip(ids, scores), key=lambda x: (-float(x[1]), x[0]))]


def git_blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def selftest():
    assert rank_scores(["c", "a", "b"], [0.1, 0.5, 0.5]) == ["a", "b", "c"]
    try:
        rank_scores(["a"], [float("nan")])
    except ValueError:
        pass
    else:
        raise AssertionError("Nonfinite score accepted")
    assert fuse(["a", "b"], ["b", "c"])[0] == "b"
    assert recall(["a", "b"], [["a"], ["b"]]) == 1
    assert metrics(["b", "a"], [["a"]])["mrr@10"] == 0.5
    assert supported_limit({"model_type": "bert", "max_position_embeddings": 512}, 512) == 512
    assert supported_limit({"model_type": "xlm-roberta", "max_position_embeddings": 514, "pad_token_id": 1}, 512) == 512
    assert supported_limit({"model_type": "bert", "max_position_embeddings": 512}, 256) == 256
    print("Selftest PASS (ranking, ties, finite scores, metrics, token limits)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", nargs="?", type=Path)
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--max-length", type=int, choices=(256, 512), default=LIMIT)
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return
    if args.work is None:
        parser.error("work directory required")
    root = args.work
    limit = args.max_length
    rows, sha = load_corpus(root/"corpus.jsonl")
    gold = validate_gold(root/"gold.json", rows)
    if sha != CORPUS_SHA or hashlib.sha256((root/"gold.json").read_bytes()).hexdigest() != GOLD_SHA:
        raise ValueError("Frozen inputs changed")
    ids = [r["id"] for r in rows]
    texts = {r["id"]: r["text"] for r in rows}
    e5 = load_dense(root/"result-e5.json", "e5", set(ids), gold)
    prior_path = root/"result-candidates.json"
    prior = json.loads(prior_path.read_text())
    if (prior["corpus_sha256"] != sha or prior["gold_sha256"] != GOLD_SHA
            or prior["chunks"] != len(rows) or set(prior["queries"]) != set(QUERIES)):
        raise ValueError("Candidate baseline mismatch")
    bm25 = BM25([normalize(r["text"]) for r in rows])
    fixed = {}
    for q, query in QUERIES.items():
        nq = normalize(query)
        terms = set(nq.split())
        eligible = {cid for cid, doc in zip(ids, bm25.docs) if terms.intersection(doc)}
        lex = [cid for cid in bm25.search(nq, ids, len(ids)) if cid in eligible][:30]
        candidates = list(dict.fromkeys(lex + e5[q]))
        old = prior["queries"][q]["variants"]["normalized_30"]
        if candidates != old["candidates"] or not math.isclose(
                recall(candidates, gold[q]), old["union_e5_10"], abs_tol=1e-12):
            raise ValueError("Candidate set drift: " + q)
        fixed[q] = (lex, candidates)
    ceiling = sum(recall(c, gold[q]) for q, (_, c) in fixed.items())/len(fixed)
    if not math.isclose(ceiling, 0.8125, abs_tol=1e-12):
        raise ValueError("Unexpected candidate ceiling")

    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    actual_blob = git_blob(ADAPTER)
    if actual_blob != ADAPTER_BLOB:
        raise ValueError("Local BA adapter differs from verified repo blob: " + actual_blob)
    sys.path.insert(0, "/app")
    from app.retrieval.reranker import LocalCrossEncoderReranker

    start = time.monotonic()
    model = LocalCrossEncoderReranker(model_path=MODEL, threads=2, batch_size=16,
                                     max_length=limit)
    load_seconds = time.monotonic()-start
    model_sha = hashlib.sha256((MODEL/"model.onnx").read_bytes()).hexdigest()
    config = json.loads((MODEL/"config.json").read_text())
    capacity = supported_limit(config, model.tokenizer.model_max_length)
    if limit > capacity:
        raise ValueError(f"Requested {limit} exceeds verified config/tokenizer capacity {capacity}")
    if limit == 512:
        baseline = json.loads((root/"result-reranker.json").read_text())
        expected = {"corpus_sha256": sha, "gold_sha256": GOLD_SHA,
                    "candidate_file_sha256": hashlib.sha256(prior_path.read_bytes()).hexdigest(),
                    "model_sha256": model_sha, "adapter_blob": actual_blob,
                    "max_pair_tokens": 256, "threads": 2, "batch_size": 16,
                    "provider": model.info.provider}
        if any(baseline.get(k) != v for k, v in expected.items()):
            raise ValueError("256-token baseline provenance mismatch")
        for q, (_, candidates) in fixed.items():
            if set(baseline["details"][q]["cross_encoder_full_ranking"]) != set(candidates):
                raise ValueError("256-token baseline candidate mismatch: " + q)
        # Exercise the actual ONNX graph at exactly 512 input positions before ranking.
        smoke_query, smoke_text = "Test", "Test " * 1024
        shape = model._tokenize(smoke_query, [smoke_text])["input_ids"].shape
        if tuple(shape) != (1, limit):
            raise ValueError("Unexpected ONNX smoke input shape: " + str(shape))
        rank_scores(["smoke"], model.score(smoke_query, [smoke_text]))
        print(f"ONNX {limit}-token smoke PASS; capacity {capacity}", file=sys.stderr, flush=True)
    variants = {v: {} for v in ("bm25_normalized", "e5", "rrf", "cross_encoder")}
    details = {}
    for q, query in QUERIES.items():
        lex, candidates = fixed[q]
        passages = [texts[cid] for cid in candidates]
        lengths = [len(t) for t in model.tokenizer(
            [query]*len(passages), passages, truncation=False,
            add_special_tokens=True)["input_ids"]]
        start = time.monotonic()
        scores = model.score(query, passages)
        seconds = time.monotonic()-start
        ranked = rank_scores(candidates, scores)
        rankings = {"bm25_normalized": lex[:10], "e5": e5[q],
                    "rrf": fuse(lex, e5[q]), "cross_encoder": ranked[:10]}
        for v, ranking in rankings.items():
            variants[v][q] = {**metrics(ranking, gold[q]), "ranking": ranking}
        details[q] = {
            "candidate_count": len(candidates),
            "candidate_recall": recall(candidates, gold[q]),
            "pairs_over_limit": sum(n > limit for n in lengths),
            "max_pair_tokens": max(lengths, default=0),
            "rerank_seconds": seconds,
            "cross_encoder_gold_ranks": gold_ranks(ranked, gold[q]),
            "cross_encoder_full_ranking": ranked,
        }
        print(f"{q}: {len(candidates)} pairs, {seconds:.2f}s", file=sys.stderr, flush=True)
    import resource
    output = {"corpus_sha256": sha, "gold_sha256": GOLD_SHA,
              "candidate_file_sha256": hashlib.sha256(prior_path.read_bytes()).hexdigest(),
              "chunks": len(rows), "candidate_ceiling": ceiling,
              "adapter_blob": actual_blob, "model_sha256": model_sha,
              "model_path": str(MODEL), "max_pair_tokens": limit,
              "verified_config_tokenizer_capacity": capacity,
              "model_type": config["model_type"],
              "smoke_512": "PASS" if limit == 512 else "NOT_RUN",
              "provider": model.info.provider, "threads": 2, "batch_size": 16,
              "load_seconds": load_seconds,
              "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "total_pairs": sum(d["candidate_count"] for d in details.values()),
              "pairs_over_limit": sum(d["pairs_over_limit"] for d in details.values()),
              "mean_rerank_seconds": sum(d["rerank_seconds"] for d in details.values())/len(details),
              "details": details, "variants": {}}
    for v, queries in variants.items():
        output["variants"][v] = {
            "mean": {k: sum(q[k] for q in queries.values())/len(queries)
                     for k in ("recall@5", "recall@10", "mrr@10")},
            "queries": queries}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
