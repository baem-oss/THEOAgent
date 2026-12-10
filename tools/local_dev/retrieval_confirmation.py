"""AP-RE-07. Frozen corpus, new queries, section review outside ranking.
Offline only. Corpus, local embedding cache and results never enter Git.
"""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time

from retrieval_benchmark import load_corpus
from retrieval_hybrid_pilot import BM25, CORPUS_SHA, fuse
from retrieval_candidates_pilot import normalize

QUERIES = {
    "RE13": "Can. 854",
    "RE14": "Can. 976",
    "RE15": "Welche Voraussetzungen gelten für die Absolution nach einer falschen Beschuldigung eines Beichtvaters?",
    "RE16": "Wie legt Klippert die Grenzen eines Predigttextes fest?",
    "RE17": "Wie entwickelt Klippert textgemäße Anwendungen für die Predigt?",
    "RE18": "Warum kann nach Böttigheimer von Gott nur analog gesprochen werden?",
    "RE19": "Warum bleibt die christliche Theologie nach Böttigheimer unabgeschlossen?",
    "RE20": "Welche Aufgaben sollen nach dem Subsidiaritätsprinzip bei untergeordneten Gemeinschaften verbleiben?",
}
MODEL = Path("/app/models/multilingual-e5-small")
ADAPTER = Path("/app/app/embeddings/local_embedder.py")
ADAPTER_BLOB = "3d2ecce40821b01539f3e5c5f5520f52c4640b6c"


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def exact_heading(query, rows):
    m = re.fullmatch(r"Can\.\s+(\d+)", query, re.I)
    if not m:
        return None
    pattern = re.compile(r"^\s*###\s+Can\.\s+" + m[1] + r"\b", re.I | re.M)
    return [r["id"] for r in rows if r["file"].startswith("CIC_") and pattern.search(r["text"])]


def lexical(query, ids, bm25):
    q = normalize(query)
    terms = set(q.split())
    eligible = {cid for cid, doc in zip(ids, bm25.docs) if terms.intersection(doc)}
    return [cid for cid in bm25.search(q, ids, len(ids)) if cid in eligible][:30]


def reference_review(rows):
    # Consecutive IDs follow export order, not a proven original reading order.
    by_id = {r["id"]: r for r in rows}
    for q, cid in {"RE16":"C05003","RE18":"C00074","RE19":"C00161","RE20":"C03907"}.items():
        print("\n==", q, "anchor and nearby exported rows ==")
        n = int(cid[1:])
        for i in range(n, n+4):
            row = by_id.get(f"C{i:05d}")
            if row and row["file"] == by_id[cid]["file"]:
                print(row["id"], row["file"], "\n", row["text"])
    print("\n== RE17: headings and table-of-contents candidates ==")
    for row in rows:
        if "klippert" not in row["file"]:
            continue
        lines = [line.strip() for line in row["text"].splitlines()
                 if re.search(r"^\s*(?:[a-z]\s*\.|\d+\s*\.)\s*.*anwend", line, re.I)
                 and len(line.strip()) < 220]
        if lines:
            print(row["id"], " | ".join(lines))
    print("\n== RE17: passages around known application-related row ==")
    for i in range(5321, 5332):
        row = by_id.get(f"C{i:05d}")
        if row and "klippert" in row["file"]:
            print(row["id"], "\n", row["text"])


def rank(rows, sha, cache):
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
                      TOKENIZERS_PARALLELISM="false")
    os.umask(0o077)
    import numpy as np
    raw = ADAPTER.read_bytes()
    blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    if blob != ADAPTER_BLOB:
        raise ValueError("Unexpected local BA embedding adapter: " + blob)
    assets = {str(p.relative_to(MODEL)): digest(p) for p in sorted(MODEL.rglob("*")) if p.is_file()}
    if "model.onnx" not in assets:
        raise ValueError("Missing local model")
    provenance = {
        "corpus_sha256": sha, "assets": assets, "adapter_blob": blob,
        "threads": 2, "batch_size": 16, "token_limit": 512,
        "prefixes": ["query: ", "passage: "], "matrix_format": 1,
        "packages": {p: importlib.metadata.version(p) for p in
                     ("numpy", "onnxruntime", "transformers", "tokenizers")},
    }
    sys.path.insert(0, "/app")
    from app.embeddings.local_embedder import LocalEmbeddingAdapter
    start = time.monotonic()
    model = LocalEmbeddingAdapter(model_path=MODEL, threads=2, batch_size=16)
    load_seconds = time.monotonic() - start
    provenance["provider"] = model.info.provider
    start = time.monotonic()
    reused = cache.exists()
    if reused:
        with np.load(cache, allow_pickle=False) as data:
            if json.loads(data["provenance"].item()) != provenance:
                raise ValueError("Cache provenance mismatch; use a different cache path")
            matrix = data["matrix"]
    else:
        matrix = np.asarray(model.embed_texts([r["text"] for r in rows]), dtype=np.float32)
    if matrix.shape != (len(rows), 384) or matrix.dtype != np.float32 or not np.isfinite(matrix).all():
        raise ValueError("Invalid matrix")
    norms = np.linalg.norm(matrix, axis=1)
    if not np.allclose(norms, 1, atol=1e-4):
        raise ValueError("Unexpected embedding norms")
    if not reused:
        matrix /= norms[:, None]
        with tempfile.NamedTemporaryFile(dir=cache.parent, delete=False) as f:
            tmp = Path(f.name)
            try:
                np.savez(f, matrix=matrix, provenance=json.dumps(provenance, sort_keys=True))
                f.flush()
                os.fsync(f.fileno())
                os.replace(tmp, cache)
            finally:
                tmp.unlink(missing_ok=True)
    index_seconds = time.monotonic() - start
    ids = [r["id"] for r in rows]
    bm25 = BM25([normalize(r["text"]) for r in rows])
    out = {}
    for qid, query in QUERIES.items():
        start = time.monotonic()
        q = np.asarray(model.embed_query(query), dtype=np.float32)
        if q.shape != (384,) or not np.isfinite(q).all() or np.linalg.norm(q) < 1e-12:
            raise ValueError("Invalid query embedding")
        order = np.argsort(-(matrix @ (q / np.linalg.norm(q))), kind="stable")[:10]
        dense = [ids[int(i)] for i in order]
        dense_seconds = time.monotonic() - start
        start = time.monotonic()
        lex = lexical(query, ids, bm25)
        hybrid = fuse(lex, dense)
        out[qid] = {"query": query, "e5": dense, "bm25_normalized": lex[:10],
                     "rrf_normalized": hybrid, "exact_heading": exact_heading(query, rows),
                     "e5_seconds": dense_seconds, "lexical_rrf_seconds": time.monotonic()-start}
        print(qid, "ranked", file=sys.stderr, flush=True)
    print(json.dumps({"provenance": provenance, "chunks": len(rows),
                      "cache_reused": reused, "load_seconds": load_seconds,
                      "index_or_cache_seconds": index_seconds, "queries": out}, indent=2, ensure_ascii=False))


def selftest():
    rows = [{"id":"a","file":"CIC_test.md","text":"### Can. 854\nTaufe"},
            {"id":"b","file":"CIC_test.md","text":"### Can. 8540\nSonstiges"},
            {"id":"c","file":"Test.pdf","text":"### Can. 854\nTest"},
            {"id":"d","file":"Test.pdf","text":"Glaube"},
            {"id":"e","file":"Test.pdf","text":"Vernunft"}]
    assert exact_heading("Can. 854", rows) == ["a"]
    assert exact_heading("Taufe", rows) is None
    b = BM25([normalize(r["text"]) for r in rows])
    assert lexical("Taufe", [r["id"] for r in rows], b) == ["a"]
    assert fuse(["a","b"], ["b","c"])[0] == "b"
    assert len(QUERIES) == 8
    print("Selftest PASS (synthetic heading lookup, lexical filter and RRF; no inference)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["selftest","review","rank"])
    parser.add_argument("--corpus", type=Path)
    parser.add_argument("--cache", type=Path)
    args = parser.parse_args()
    if args.command == "selftest":
        return selftest()
    if args.corpus is None:
        parser.error("--corpus required")
    rows, sha = load_corpus(args.corpus)
    if sha != CORPUS_SHA:
        raise ValueError("Frozen corpus changed")
    if args.command == "review":
        return reference_review(rows)
    if args.cache is None:
        parser.error("--cache required")
    rank(rows, sha, args.cache)


if __name__ == "__main__":
    main()
