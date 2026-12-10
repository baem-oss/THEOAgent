# AP-RE-05 – Cross-Encoder-Pilot
Stand 10.12.2026. Quelle: PO-Terminalausgabe des lokalen Laufs unter /zfspool/Development/THEOAgent/retrieval-benchmark. Runner ce67fb4b70d16fc3d3570d77bf53186109db22df. Selbsttest PASS (ranking, ties, finite scores, metrics). Erfolgreicher Lauf impliziert bestandene Corpus-/Gold-Hash-, Dense-, Kandidaten- und Adapter-Blob-Prüfungen im Runner. SE hat keinen direkten Homeserver-Zugriff. Kein nativer OpenWebUI-/DRS-Test.
## Verfahren
Unverändert 5852 Chunks, 8 Queries, Goldreferenzen wie AP-RE-02 bis 04. Kandidaten: normalisiertes BM25 Top30 plus E5 Top10, exakt AP-RE-04 normalized_30; kein erneutes Embedding. Kandidatenobergrenze Macro-Recall .8125, 283 Anfrage-Text-Paare insgesamt. RRF und Cross-Encoder gleiche Kandidaten. BA-Gutachter v1-rollback Container, vorhandener LocalCrossEncoderReranker (Repo baem-oss/BA-Gutachter, Commit 3b7ad77140d13de5665882171f669da5543911cc, app/retrieval/reranker.py, Blob 3f11dea92ac58bc1097dcf1d4758eeee70f1f796); msmarco-MiniLM-L6-en-de-v1 ONNX, 256 Tokens je Paar, batch16, 2 Threads, CPU-Limit 2, RAM-Limit 3 GiB, network none, read-only. Modell-SHA256 im lokalen JSON, in übermittelter Ausgabe nicht enthalten.
## Resultate
| Variante | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|
| BM25 normalisiert | .5000 | .6250 | .4241 |
| E5 | .3125 | .5000 | .3095 |
| RRF | .5000 | .6250 | .3594 |
| Cross-Encoder | .7500 | .7500 | .4208 |

| Query | Kandidaten | Sollränge Cross-Encoder | Paare über 256 Tokens | Rerank s |
|---|---:|---|---:|---:|
| RE05 | 40 | 2 | 6 | 2.695 |
| RE06 | 31 | 3 | 1 | 2.419 |
| RE07 | 37 | 3, 5 | 9 | 2.844 |
| RE08 | 34 | 1 | 6 | 2.695 |
| RE09 | 33 | 5 | 6 | 2.574 |
| RE10 | 36 | 1 | 3 | 3.118 |
| RE11 | 36 | nicht im Kandidatenset, 14 | 28 | 2.777 |
| RE12 | 36 | nicht im Kandidatenset | 20 | 2.862 |

Mean rerank seconds 2.747775670741248 (nur score, ohne vollständige Retrieval-Latenz), load 1.5249358309956733 s, peak process RSS 853232 KiB. 79/283 Paare über Limit (27.92 %). ONNX-Telemetrie-ID-Warnung und fehlendes PyTorch im ONNX-Image ohne Laufabbruch.
## Bewertung
Gegenüber RRF Recall@5 +25 Pp., Recall@10 +12.5 Pp., MRR +0.0614 (gerundete Ausgabe). BM25-only MRR knapp besser. Qualitätsziel gegenüber RRF erreicht; Latenz SE-Einschätzung für explorativen lokalen Einsatz vertretbar, keine verbindliche SLA oder PO-Abnahme. RE05–10 alle Sollgruppen in Top5. 7/10 Sollgruppen in Top5/10, Macro-Recall .75; Kandidatenmenge enthält 8/10 Gruppen. RE11 zweite Gruppe auf Rang14, erste fehlt; RE12 fehlt. Nicht alle relevanten Corpusstellen annotiert. Keine Aussage über allgemeine fachliche Antwortqualität.
## Nächster Schritt
Bevor Chunking geändert wird: kontrollierte Variation des Cross-Encoder-Paarlimits (256 vs 512 nur nach Prüfung des tatsächlich installierten Modell-/Tokenizerlimits und ONNX-Kompatibilität). Identische Kandidaten, Queries, Gold, Adapter, Modell; nur max_length ändern. Trunkierung, Recall/MRR, Ressourcen und Ränge vergleichen. Nicht unterstellen, dass Trunkierung die RE11-Fehlplatzierung verursacht; RE11/12 fehlende Kandidaten sind separat zu diagnostizieren. Danach Dokumentenerschließung/Chunking und unabhängige Bestätigung. Keine Änderung produktiver Komponenten, Baseline, Praxiserprobung oder Freigabe. Geschützte Texte bleiben lokal.
