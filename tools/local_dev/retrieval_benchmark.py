"""AP-RE-02 local retrieval pilot. No LLM, web, index writes or remote model loading.

Export in OpenWebUI, review passages locally, then rank in isolated containers.
Keep all corpus, labels and output files outside the repository.
"""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import time

COLLECTION = "THEOBald-Fachbilbiothek"
FILES = {
    "CIC_B04_0849-0863_Taufe.md": 19,
    "CIC_B04_0972-0986_Sakrament_der_Busse.md": 18,
    "vom text zur predigt_klippert, wolfgang.epub": 930,
    "Böttigheimer.pdf": 2554,
    "CIC_B04_0840-0848_Sakramente_allgemein.md": 13,
    "Fundamentalpastoral.pdf": 957,
    "Kompendium_der_Soziallehre.pdf": 1361,
}
QUERIES = {
    "RE05": "Can. 861",
    "RE06": "Wer darf im Notfall die Taufe spenden?",
    "RE07": "Can. 983 und 984 Beichtgeheimnis",
    "RE08": "Darf ein Priester Wissen aus der Beichte zum Nachteil des Beichtenden verwenden?",
    "RE09": "Klippert Sprungbrett-Predigt",
    "RE10": "Wie wird die Zielsetzung einer Predigt aus dem Bibeltext entwickelt?",
    "RE11": "Böttigheimer Thomas von Aquin Glaube und Vernunft",
    "RE12": "Welche Grenzen hat natürliche Vernunft bei der Erkenntnis des göttlichen Heilswillens?",
}


def read_only(path):
    con = sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True)
    con.execute("PRAGMA query_only=ON")
    return con


def export():
    root = Path(os.getenv("DATA_DIR", "/app/backend/data"))
    with read_only(root / "webui.db") as db:
        ids = db.execute("SELECT id FROM knowledge WHERE name=?", (COLLECTION,)).fetchall()
        if len(ids) != 1:
            raise ValueError("Expected exactly one theological collection")
        kid = ids[0][0]
        rows = db.execute("""
            SELECT f.id, f.filename FROM knowledge_file kf
            JOIN file f ON f.id=kf.file_id WHERE kf.knowledge_id=?
        """, (kid,)).fetchall()
    chosen = [(fid, name) for fid, name in rows if name in FILES]
    if collections.Counter(name for _, name in chosen) != collections.Counter(FILES.keys()):
        raise ValueError("Missing or duplicate pilot files")
    corpus = []
    with read_only(root / "vector_db/chroma.sqlite3") as db:
        for fid, name in sorted(chosen, key=lambda x: x[1]):
            chunks = db.execute("""
                SELECT e.id, d.string_value
                FROM embeddings e
                JOIN segments s ON s.id=e.segment_id
                JOIN collections c ON c.id=s.collection
                JOIN embedding_metadata m ON m.id=e.id
                JOIN embedding_metadata d ON d.id=e.id
                WHERE c.name=? AND m.key='file_id' AND m.string_value=?
                AND d.key='chroma:document' ORDER BY e.id
            """, (kid, fid)).fetchall()
            if len(chunks) != FILES[name]:
                raise ValueError(f"Corpus changed: {name}, {len(chunks)} chunks")
            for eid, text in chunks:
                if not isinstance(text, str) or not text.strip():
                    raise ValueError("Empty or invalid chunk")
                meta = dict(db.execute("""
                    SELECT key, COALESCE(string_value, int_value, float_value, bool_value)
                    FROM embedding_metadata WHERE id=?
                    AND key IN ('page','page_label','start_index','chapter','section','title')
                """, (eid,)).fetchall())
                corpus.append({"id": f"C{len(corpus)+1:05d}", "file": name,
                               "text": text, "meta": meta})
    for row in corpus:
        print(json.dumps(row, ensure_ascii=False))
    print(f"Exported {len(corpus)} chunks", file=sys.stderr)


def load_corpus(path):
    raw = Path(path).read_bytes()
    rows = [json.loads(line) for line in raw.splitlines() if line.strip()]
    ids = [r["id"] for r in rows]
    if len(set(ids)) != len(ids) or collections.Counter(r["file"] for r in rows) != FILES:
        raise ValueError("Corpus does not match frozen pilot inventory")
    return rows, hashlib.sha256(raw).hexdigest()


def review(args):
    rows, _ = load_corpus(args.corpus)
    pattern = re.compile(args.pattern, re.I)
    for row in rows:
        if args.file.casefold() in row["file"].casefold() and pattern.search(row["text"]):
            print(row["id"], row["file"], json.dumps(row["meta"], ensure_ascii=False))
            print(row["text"], "\n")


def validate_gold(path, rows):
    gold = json.loads(Path(path).read_text(encoding="utf-8"))
    if set(gold) != set(QUERIES):
        raise ValueError("Gold must define all eight queries")
    valid = {r["id"]: r["file"] for r in rows}
    expected = {
        "RE05": "CIC_B04_0849-0863_Taufe.md",
        "RE06": "CIC_B04_0849-0863_Taufe.md",
        "RE07": "CIC_B04_0972-0986_Sakrament_der_Busse.md",
        "RE08": "CIC_B04_0972-0986_Sakrament_der_Busse.md",
        "RE09": "vom text zur predigt_klippert, wolfgang.epub",
        "RE10": "vom text zur predigt_klippert, wolfgang.epub",
        "RE11": "Böttigheimer.pdf", "RE12": "Böttigheimer.pdf",
    }
    for q, groups in gold.items():
        # One group per required evidence point; alternative chunks within group.
        if not isinstance(groups, list) or not groups:
            raise ValueError(f"Missing evidence groups: {q}")
        for group in groups:
            if not isinstance(group, list) or not group or any(
                not isinstance(cid, str) or valid.get(cid) != expected[q] for cid in group
            ):
                raise ValueError(f"Invalid evidence group: {q}")
    return gold


def metrics(ranking, groups):
    def recall(k):
        found = set(ranking[:k])
        return sum(bool(found.intersection(g)) for g in groups) / len(groups)
    relevant = set().union(*map(set, groups))
    rr = next((1 / i for i, cid in enumerate(ranking[:10], 1) if cid in relevant), 0.0)
    return {"recall@5": recall(5), "recall@10": recall(10), "mrr@10": rr}


def rank(args):
    import numpy as np
    rows, fingerprint = load_corpus(args.corpus)
    gold = validate_gold(args.gold, rows)
    # Require local assets, forbid model/tokenizer download.
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    model_path = Path(args.model_path).resolve()
    if not model_path.is_dir():
        raise ValueError("Local model directory required")
    texts = [r["text"] for r in rows]
    start = time.monotonic()
    if args.model == "minilm":
        import torch
        from sentence_transformers import SentenceTransformer
        torch.set_num_threads(2)
        model = SentenceTransformer(str(model_path), device="cpu",
                                    local_files_only=True, trust_remote_code=False)
        if model.max_seq_length != 256:
            raise ValueError(f"Unexpected MiniLM limit: {model.max_seq_length}")
        def encode(t):
            return model.encode(t, batch_size=16, normalize_embeddings=True,
                                convert_to_numpy=True, show_progress_bar=False)
        encode_docs = encode
        encode_query = lambda q: encode([q])[0]
        tokenizer, limit, prefix = model.tokenizer, 256, ""
    else:
        sys.path.insert(0, "/app")
        from app.embeddings.local_embedder import LocalEmbeddingAdapter
        model = LocalEmbeddingAdapter(model_path=model_path, threads=2, batch_size=16)
        encode_docs, encode_query = model.embed_texts, model.embed_query
        tokenizer, limit, prefix = model.tokenizer, 512, "passage: "
    load_seconds = time.monotonic() - start
    lengths = []
    for i in range(0, len(texts), 64):
        lengths.extend(len(x) for x in tokenizer(
            [prefix + t.strip() for t in texts[i:i+64]],
            truncation=False, add_special_tokens=True)["input_ids"])
    start = time.monotonic()
    matrix = np.asarray(encode_docs(texts), dtype=np.float32)
    index_seconds = time.monotonic() - start
    if matrix.shape != (len(rows), 384) or not np.isfinite(matrix).all():
        raise ValueError("Unexpected embedding matrix")
    norms = np.linalg.norm(matrix, axis=1)
    if np.any(norms < 1e-12):
        raise ValueError("Zero embedding")
    matrix /= norms[:, None]
    results = {}
    for qid, query in QUERIES.items():
        start = time.monotonic()
        q = np.asarray(encode_query(query), dtype=np.float32)
        if q.shape != (384,) or not np.isfinite(q).all() or np.linalg.norm(q) < 1e-12:
            raise ValueError("Invalid query embedding")
        scores = matrix @ (q / np.linalg.norm(q))
        order = np.argsort(-scores, kind="stable")[:10]
        ranking = [rows[int(i)]["id"] for i in order]
        results[qid] = {**metrics(ranking, gold[qid]), "seconds": time.monotonic()-start,
                        "ranking": ranking}
    summary = {k: sum(r[k] for r in results.values()) / len(results)
               for k in ("recall@5", "recall@10", "mrr@10")}
    import resource
    print(json.dumps({
        "model": args.model, "corpus_sha256": fingerprint,
        "gold_sha256": hashlib.sha256(Path(args.gold).read_bytes()).hexdigest(),
        "chunks": len(rows), "token_limit": limit,
        "chunks_over_token_limit": sum(n > limit for n in lengths),
        "load_seconds": load_seconds, "index_seconds": index_seconds,
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "mean": summary, "queries": results,
    }, indent=2))


def selftest():
    assert sum(FILES.values()) == 5852
    assert len(QUERIES) == 8
    assert metrics(["a", "x", "b"], [["a", "c"], ["b"]]) == {
        "recall@5": 1.0, "recall@10": 1.0, "mrr@10": 1.0}
    assert metrics(["x"] * 5 + ["b"], [["a"], ["b"]]) == {
        "recall@5": 0.0, "recall@10": 0.5, "mrr@10": 1/6}
    assert metrics(["x"], [["a"]]) == {
        "recall@5": 0.0, "recall@10": 0.0, "mrr@10": 0.0}
    print("Selftest PASS (inventory and metrics only)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("export")
    sub.add_parser("selftest")
    p = sub.add_parser("review")
    p.add_argument("corpus")
    p.add_argument("file")
    p.add_argument("pattern")
    p = sub.add_parser("rank")
    p.add_argument("corpus")
    p.add_argument("gold")
    p.add_argument("model", choices=("minilm", "e5"))
    p.add_argument("model_path")
    args = parser.parse_args()
    if args.command == "export":
        export()
    elif args.command == "review":
        review(args)
    elif args.command == "rank":
        rank(args)
    else:
        selftest()


if __name__ == "__main__":
    main()
