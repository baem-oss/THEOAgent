# AP-RE-03 – Lexikalischer und hybrider Retrieval-Pilot
Stand 10.12.2026. Quelle: vom PO gelieferte Terminalausgaben der lokalen Ausführung. SE hat keinen direkten Homeserver-Zugriff. Runner: 323014573a11aaaf962bbe1cf27c28a4bae7efcb. Selbsttest PASS (synthetic BM25, RRF, metrics). Erfolgreiche Runner-Ausführung setzt Übereinstimmung der eingefrorenen Corpus-/Gold-Hashes und Konsistenz der Dense-Ranglisten voraus (siehe AP-RE-02-Bericht). Arbeitsverzeichnis /zfspool/Development/THEOAgent/retrieval-benchmark. Keine erneute Embedding-Berechnung, kein LLM, keine Änderungen an produktiven Indizes.

## Verfahren und Grenzen
5852 Chunks, 8 unveränderte Queries RE05–12 und unveränderte Goldreferenzen. BM25Okapi-Formel, whitespace split, keine Normalisierung oder Dateinamenanreicherung; Top 10. Fusion mit gespeicherten Dense-Top-10 mittels gleichgewichteter RRF (c=60), Ausgabe Top 10. Vereinfachter lokaler Pilot, keine vollständige Reproduktion der nativen OpenWebUI-Pipeline (kein RerankCompressor, mögliche Unterschiede bei Tokenisierung der Query und Tie-Breaking). Kein Live-Test. BM25-Build 0.421413697 s, keine vollständige Latenzmessung. Recall bezeichnet Abdeckung der festgelegten Goldgruppen, nicht sämtlicher relevanter Corpusstellen.

| Variante | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|
| BM25 | 0.5000 | 0.5000 | 0.4167 |
| MiniLM | 0.1875 | 0.3125 | 0.1458 |
| E5-small | 0.3125 | 0.5000 | 0.3095 |
| MiniLM + BM25 RRF | 0.3750 | 0.5000 | 0.2262 |
| E5 + BM25 RRF | 0.5000 | 0.5000 | 0.3542 |

## Detailanalyse Recall@10 und Union
Union = Vereinigung der BM25- und E5-Top-10 (bis zu 20 Kandidaten), ohne Rangfolge und ohne Beschränkung auf 10.

| Fall | BM25 | MiniLM | E5 | MiniLM RRF | E5 RRF | Union |
|---|---:|---:|---:|---:|---:|---:|
| RE05 | 1 | 0 | 0 | 1 | 1 | 1 |
| RE06 | 1 | 1 | 1 | 1 | 1 | 1 |
| RE07 | 1 | 0.5 | 1 | 1 | 1 | 1 |
| RE08 | 1 | 0 | 1 | 1 | 1 | 1 |
| RE09 | 0 | 1 | 0 | 0 | 0 | 0 |
| RE10 | 0 | 0 | 1 | 0 | 0 | 1 |
| RE11 | 0 | 0 | 0 | 0 | 0 | 0 |
| RE12 | 0 | 0 | 0 | 0 | 0 | 0 |
| Macro | 0.5 | 0.3125 | 0.5 | 0.5 | 0.5 | 0.625 |

RE10 zeigt Rangfusionsverlust, RE09 denselben Effekt bei MiniLM-RRF. Union aller drei gespeicherten Listen ergibt aus diesen Daten rechnerisch 0.75 (nicht separat ausgeführt). Bei RE11/12 fehlen Goldtreffer in allen Listen. Kirchenrecht RE05–08 im BM25 vollständig; homiletische Fälle gemischt, fundamentaltheologische Fälle ohne Goldtreffer. Keine generelle Aussage über Fachgebiete bei n=8 und begrenztem Gold. BM25 hat beste gemessene MRR, E5 bleibt wegen AP-RE-02 inklusive Tokenlimit bevorzugter Dense-Kandidat. Kein ausreichender Nachweis für globale Migration.

## Nächster Schritt (SE-Vorschlag)
Zuerst Kandidatengewinnung untersuchen: exakte Referenzen deterministisch, benannte Werke als Suchscope, BM25 mit sinnvoller Normalisierung und größerer Kandidatenzahl. Kandidaten-Recall vor Reranking messen. RE11/12 gezielt diagnostizieren, ohne Gold oder ursprüngliche Queries nachträglich zu ändern; Scope-/Query-Varianten separat kennzeichnen. Erst dann den vorhandenen BA-Cross-Encoder auf begrenzter Kandidatenmenge prüfen. Nach explorativer Optimierung unabhängige neue Testfälle zur Bestätigung vorsehen. Keine Freigabe oder Änderungen an Core, Baseline, Praxiserprobung oder OpenWebUI. Geschützte Texte bleiben lokal.
