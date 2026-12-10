"""AP-RE-04: offline candidate coverage, no model inference or gold tuning."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata

from retrieval_benchmark import QUERIES, load_corpus, validate_gold
from retrieval_hybrid_pilot import BM25, CORPUS_SHA, GOLD_SHA, load_dense

DEPTHS = (10, 30, 70)
# Explicit work names only, detected in the query, never from gold.
WORKS = {"klippert": "klippert", "böttigheimer": "böttigheimer"}


def normalize(text):
    text = unicodedata.normalize("NFKC", text).replace("\u00ad", "")
    text = re.sub(r"(?<=[^\W\d_])[-\u2010][ \t]*\r?\n[ \t]*(?=[^\W\d_])", "", text)
    return " ".join(re.findall(r"[^\W_]+", text.casefold()))


def scope(query, rows):
    terms = set(normalize(query).split())
    names = [name for name in WORKS if name in terms]
    if not names:
        return None
    ids = {r["id"] for r in rows if any(
        WORKS[name] in r["file"].casefold() for name in names)}
    return ids or None


def recall(ranking, groups):
    found = set(ranking)
    return sum(bool(found.intersection(g)) for g in groups) / len(groups)


def gold_ranks(ranking, groups):
    positions = {cid: i for i, cid in enumerate(ranking, 1)}
    return [min((positions[cid] for cid in group if cid in positions), default=None)
            for group in groups]


def selftest():
    assert normalize("Sprungbrett-Predigt, CAN. 861") == "sprungbrett predigt can 861"
    assert normalize("Ver-\nnunft") == "vernunft"
    assert normalize("Glau\u00adbe") == "glaube"
    rows = [{"id": "a", "file": "Klippert.epub"}, {"id": "b", "file": "Andere.pdf"}]
    assert scope("Klippert Predigt", rows) == {"a"}
    assert scope("Predigt", rows) is None
    assert recall(["a"], [["a"], ["b"]]) == 0.5
    assert gold_ranks(["b", "a"], [["a"], ["x"]]) == [2, None]
    b = BM25([normalize(t) for t in ["CAN. 861", "Can. 983", "Predigt", "Text", "Glaube"]])
    assert b.search(normalize("Can 861"), list("abcde"), 1) == ["a"]
    print("Selftest PASS (normalization, scope, BM25, coverage)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", nargs="?", type=Path)
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return
    if args.work is None:
        parser.error("work directory required")
    root = args.work
    rows, sha = load_corpus(root/"corpus.jsonl")
    gold = validate_gold(root/"gold.json", rows)
    if sha != CORPUS_SHA or hashlib.sha256((root/"gold.json").read_bytes()).hexdigest() != GOLD_SHA:
        raise ValueError("Frozen inputs changed")
    ids = [r["id"] for r in rows]
    dense = {model: load_dense(root/f"result-{model}.json", model, set(ids), gold)
             for model in ("minilm", "e5")}
    previous = json.loads((root/"result-hybrid.json").read_text())
    if previous["corpus_sha256"] != sha or previous["gold_sha256"] != GOLD_SHA:
        raise ValueError("Hybrid baseline mismatch")
    raw = BM25([r["text"] for r in rows])
    normalized = BM25([normalize(r["text"]) for r in rows])
    out = {"corpus_sha256": sha, "gold_sha256": GOLD_SHA, "chunks": len(rows),
           "depths": DEPTHS, "queries": {}, "mean": {}}
    for q, query in QUERIES.items():
        raw_rank = raw.search(query, ids, len(ids))
        if raw_rank[:10] != previous["variants"]["bm25"]["queries"][q]["ranking"]:
            raise ValueError("BM25 baseline drift: " + q)
        nq = normalize(query)
        # Exclude no-term-match chunks from normalized lists; raw stays unchanged.
        terms = set(nq.split())
        eligible = {cid for cid, doc in zip(ids, normalized.docs) if terms.intersection(doc)}
        norm_rank = [cid for cid in normalized.search(nq, ids, len(ids)) if cid in eligible]
        scoped = scope(query, rows)
        scoped_rank = [cid for cid in norm_rank if scoped is None or cid in scoped]
        ranks = {"raw": raw_rank, "normalized": norm_rank, "scoped": scoped_rank}
        result = {"scope_applied": scoped is not None, "scope_size": len(scoped) if scoped else None,
                  "gold_ranks": {v: gold_ranks(rank, gold[q]) for v, rank in ranks.items()},
                  "variants": {}}
        for v, rank in ranks.items():
            for k in DEPTHS:
                lexical = rank[:k]
                # Dense remains fixed at 10. Union is unranked, not Recall@k.
                candidates = list(dict.fromkeys(lexical + dense["e5"][q]))
                result["variants"][f"{v}_{k}"] = {
                    "lexical_recall": recall(lexical, gold[q]),
                    "union_e5_10": recall(candidates, gold[q]),
                    "candidate_count": len(candidates),
                    "candidates": candidates}
        result["all_original_top10_union"] = recall(
            raw_rank[:10] + dense["e5"][q] + dense["minilm"][q], gold[q])
        out["queries"][q] = result
    for v in next(iter(out["queries"].values()))["variants"]:
        records = [r["variants"][v] for r in out["queries"].values()]
        out["mean"][v] = {key: sum(r[key] for r in records)/len(records)
                          for key in ("lexical_recall", "union_e5_10", "candidate_count")}
    out["mean_all_original_top10_union"] = sum(
        r["all_original_top10_union"] for r in out["queries"].values())/len(QUERIES)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
