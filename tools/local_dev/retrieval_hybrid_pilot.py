"""AP-RE-03: offline lexical + RRF diagnostic, not native OpenWebUI hybrid.
Reuse frozen dense top-10 rankings; no embeddings, dependencies or network.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import time

from retrieval_benchmark import QUERIES, load_corpus, validate_gold, metrics

CORPUS_SHA = "0c3ce0e7b50766d856e0327b4784be94dffa14959af634e8f03273333c234ca7"
GOLD_SHA = "8715e6b71777ecc122df81799a281160256a976d35aa23b95d029ec21dec4e5f"


class BM25:
    """BM25Okapi formula, including average-IDF floor; whitespace tokenization
    as in the examined OpenWebUI fallback. No normalization or filename boost.
    """
    def __init__(self, texts, k1=1.5, b=0.75, epsilon=0.25):
        self.docs = [Counter(t.split()) for t in texts]
        self.lengths = [sum(d.values()) for d in self.docs]
        n = len(self.docs)
        if not n or not sum(self.lengths):
            raise ValueError("Empty BM25 corpus")
        self.avg = sum(self.lengths) / n
        self.k1, self.b = k1, b
        df = Counter(term for doc in self.docs for term in doc)
        self.idf = {t: math.log(n-f+0.5)-math.log(f+0.5) for t, f in df.items()}
        floor = epsilon * sum(self.idf.values()) / len(self.idf)
        self.idf = {t: floor if v < 0 else v for t, v in self.idf.items()}

    def search(self, query, ids, k=10):
        terms = query.split()
        scores = []
        for doc, length in zip(self.docs, self.lengths):
            norm = self.k1 * (1-self.b + self.b*length/self.avg)
            score = sum(self.idf.get(t, 0) * doc[t] * (self.k1+1) /
                        (doc[t]+norm) for t in terms)
            scores.append(score)
        order = sorted(range(len(ids)), key=lambda i: (-scores[i], i))
        return [ids[i] for i in order[:k]]


def fuse(lexical, dense, c=60):
    scores = {}
    for ranking in (lexical, dense):
        for rank, cid in enumerate(ranking, 1):
            scores[cid] = scores.get(cid, 0.0) + 0.5/(c+rank)
    return sorted(scores, key=lambda cid: (-scores[cid], cid))[:10]


def load_dense(path, model, ids, gold):
    data = json.loads(path.read_text())
    if (data["model"] != model or data["corpus_sha256"] != CORPUS_SHA
            or data["gold_sha256"] != GOLD_SHA or data["chunks"] != len(ids)
            or set(data["queries"]) != set(QUERIES)):
        raise ValueError("Dense run does not match frozen benchmark")
    result = {}
    for q, row in data["queries"].items():
        ranking = row["ranking"]
        if len(ranking) != 10 or len(set(ranking)) != 10 or not set(ranking) <= ids:
            raise ValueError("Invalid dense ranking")
        for key, value in metrics(ranking, gold[q]).items():
            if not math.isclose(value, row[key], abs_tol=1e-12):
                raise ValueError("Dense metric mismatch")
        result[q] = ranking
    return result


def selftest():
    b = BM25(["Can. 861 Taufe", "Can. 983 Beichte", "Predigt", "Text", "Glaube"])
    assert b.search("861", ["a","b","c","d","e"], 1) == ["a"]
    assert fuse(["a","b"], ["b","c"])[0] == "b"
    assert len(set(fuse(["a","b"], ["b","c"]))) == 3
    assert metrics(["a"], [["a"]])["recall@10"] == 1
    print("Selftest PASS (synthetic BM25, RRF, metrics)")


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
    start = time.monotonic()
    bm25 = BM25([r["text"] for r in rows])
    build = time.monotonic()-start
    output = {"corpus_sha256": sha, "gold_sha256": GOLD_SHA, "chunks": len(rows),
              "method": "whitespace BM25Okapi + equal-weight RRF c=60, top10+top10, no compressor",
              "bm25_build_seconds": build, "variants": {}}
    variants = {v: {} for v in ("bm25", "minilm", "e5", "minilm_rrf", "e5_rrf")}
    for q, query in QUERIES.items():
        start = time.monotonic()
        lex = bm25.search(query, ids)
        elapsed = time.monotonic()-start
        rankings = {"bm25": lex, "minilm": dense["minilm"][q], "e5": dense["e5"][q],
                    "minilm_rrf": fuse(lex, dense["minilm"][q]),
                    "e5_rrf": fuse(lex, dense["e5"][q])}
        for v, ranking in rankings.items():
            variants[v][q] = {**metrics(ranking, gold[q]), "ranking": ranking}
        variants["bm25"][q]["seconds"] = elapsed
    for v, queries in variants.items():
        mean = {k: sum(q[k] for q in queries.values())/len(queries)
                for k in ("recall@5", "recall@10", "mrr@10")}
        output["variants"][v] = {"mean": mean, "queries": queries}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
