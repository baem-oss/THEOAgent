# AP-RE-05b – Cross-Encoder-Tokenlimit
Stand 10.12.2026. Quelle: vom PO gelieferte Terminalausgabe der lokalen Ausführung. Runner 6e9f91a259f89e680fe2ccaba23959e2887c56fd. ONNX 512-token smoke PASS; capacity 512. Erfolgreicher Lauf impliziert bestandene Prüfungen der Corpus-/Gold-Hashes, Kandidaten, Modell-SHA256 und Adapter-Blob gegen den 256-Token-Referenzlauf. Kein direkter Homeserver-Zugriff des SE; kein nativer OpenWebUI-/DRS-Test.
## Verfahren
Identische acht Queries, 5852 Chunks, Goldgruppen, 283 Anfrage-Text-Paare (BM25 normalisiert Top30 + E5 Top10), Modell und vorhandener BA-Gutachter-Adapter, CPU-Limit 2, RAM-Limit 3 GiB, Batch16, 2 Threads; nur max_length 256 vs 512 variiert. Der 512-Lauf enthält zusätzlich einen ONNX-Smoke-Test vor der eigentlichen Messung. Referenzlauf aus AP-RE-05. Peak-RSS kann auch den Smoke-Test umfassen; Ladezeit und einzelne Laufzeiten sind Einzelmessungen unter paralleler Hostlast.
| Messgröße | 256 | 512 |
|---|---:|---:|
| Recall@5 | .7500 | .5625 |
| Recall@10 | .7500 | .7500 |
| MRR@10 | .4208 | .4062 |
| Paare über Limit | 79 | 2 |
| Mean rerank seconds | 2.748 | 3.657 |
| Load seconds | 1.525 | 1.253 |
| Peak process RSS KiB | 853232 | 1065360 |

| Query | Goldränge 256 | Goldränge 512 | Rerank 512 s (gerundet) |
|---|---|---|---:|
| RE05 | 2 | 2 | 6.36 |
| RE06 | 3 | 3 | 2.44 |
| RE07 | 3, 5 | 4, 6 | 3.63 |
| RE08 | 1 | 1 | 3.19 |
| RE09 | 5 | 6 | 3.21 |
| RE10 | 1 | 1 | 3.08 |
| RE11 | fehlt, 14 | fehlt, 14 | 4.00 |
| RE12 | fehlt | fehlt | 3.34 |

## Entscheidung im explorativen Entwicklungsrahmen
256 Tokens bleiben bevorzugt: Recall@5 bei 512 um 18.75 Prozentpunkte schlechter, Recall@10 gleich, MRR geringfügig schlechter; Score-Latenz ca. 33 % höher, Prozess-Peak-RSS ca. 25 % höher. Limitüberschreitung sinkt um 97.47 %, jedoch ohne beobachteten Qualitätsgewinn. Keine Kausalität zu einzelnen inhaltlichen Mechanismen nachgewiesen. Die technische 512-Kompatibilität ist für das lokale Modell belegt. Keine Änderung der produktiven Konfiguration, keine Baseline-/Release-Freigabe.
## Nächster Schritt
AP-RE-06: gezielte Diagnose der verbliebenen Referenzlücken RE11/12 und der Dokumentenerschließung (Textqualität, zusammenhängende Passagen, Kapitel-/Seiteninformationen, Query-/Quellenzugriff) vor einer generellen Änderung des Chunkings. Originalcorpus und Gold unverändert erhalten. Volltexte lokal halten; keine geschützten Inhalte ins Repository. Für etwaige neue Chunking-Varianten Referenzpassagen anhand Originaltextpositionen neu zuordnen und getrennte Ergebnisse dokumentieren. Unabhängige neue Testfälle zur Bestätigung vor Integrationsentscheidung vorsehen. 
