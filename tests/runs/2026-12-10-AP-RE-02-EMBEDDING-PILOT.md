# AP-RE-02 – Embedding-Pilot: Ergebnis 10.12.2026
Quelle: PO-Terminalausgabe beider abgeschlossener Modellläufe; Ausführung auf Homeserver, nicht durch SE. Runner-Commit f5e0ca5429b0192d21a6afe8771d9fd1f26a171f. Selbsttest und Export laut PO PASS. Kein fachlicher Abnahmenachweis. Lokale Arbeitsdaten außerhalb des Git-Checkouts unter /zfspool/Development/THEOAgent/retrieval-benchmark (PO gewünschter Pfad).
## Eingefrorene Eingaben
- corpus SHA-256: 0c3ce0e7b50766d856e0327b4784be94dffa14959af634e8f03273333c234ca7
- gold SHA-256: 8715e6b71777ecc122df81799a281160256a976d35aa23b95d029ec21dec4e5f
- Beide Ergebnisse melden exakt diese Hashes, 5852 Chunks, 8 Queries (RE05–12). Sieben Dateien, ca. 13.34 % der 43867 Chunks. DV und KKK nicht als separate Dokumente im Inventar; RE01–04 nicht im Pilot. Nicol: keine Chunks über file_id zugeordnet; Ursache offen.
- Gold: RE05/06 C02584; RE07 C02601 und C02602; RE08 C02602; RE09 C04973; RE10 C05241; RE11 C00103 und C00105; RE12 C00105. Volltexte der markierten Passagen im Chat geprüft; RE10 vor Laufbeginn korrigiert. Keine vollständige Relevanzannotation aller Chunks; Recall ist Abdeckung dieser Sollfundstellen, kein allgemeiner Corpus-Recall. Keine nachträgliche Goldänderung.
- MiniLM: lokaler Snapshot 1110a243fdf4706b3f48f1d95db1a4f5529b4d41, OpenWebUI v0.11.4 Image, PyTorch; E5: BA-Gutachter v1-rollback ONNX, bestehender Adapter, query:/passage:. Beide CPU-Limit 2, RAM-Limit 3 GiB, network none, getrennte Vektormatrizen, cosine, exakte NumPy-Rangfolge. Kein Chroma-ANN-Live-Test, kein LLM.

## Resultate
| Messgröße | MiniLM | E5-small |
|---|---:|---:|
| Macro Recall@5 | 0.1875 | 0.3125 |
| Macro Recall@10 | 0.3125 | 0.5 |
| MRR@10 | 0.1458333333 | 0.3095238095 |
| Tokenlimit | 256 | 512 |
| Chunks über Limit | 5428 | 54 |
| Modell laden (s) | 12.295 | 6.012 |
| Embedding-Berechnung (s) | 1103.265 | 2336.039 |
| Prozess-Peak-RSS (KiB) | 1011728 | 1894352 |
| Mittlere Query-Zeit inkl. Embedding und Ranking (s) | 0.11234 | 0.08932 |

| Query | Recall@10 MiniLM | Recall@10 E5 | erster Sollrang MiniLM | erster Sollrang E5 |
|---|---:|---:|---:|---:|
| RE05 | 0 | 0 | – | – |
| RE06 | 1 | 1 | 2 | 3 |
| RE07 | 0.5 | 1 | 2 | 1 |
| RE08 | 0 | 1 | – | 1 |
| RE09 | 1 | 0 | 6 | – |
| RE10 | 0 | 1 | – | 7 |
| RE11 | 0 | 0 | – | – |
| RE12 | 0 | 0 | – | – |

E5 verbessert die mittlere Abdeckung um 18.75 Prozentpunkte; MRR +0.16369. RE09 Regression; drei Queries bei beiden ohne Solltreffer. MiniLM 92.75 % und E5 0.92 % über Tokenlimit (nur Pilot; verschiedene Tokenizer). Vollständiger Chunk bleibt gespeichert, Eingabe zur Modellberechnung wird begrenzt. E5 Indexierung rund 2.12x länger; unterschiedliche Inferenzumgebungen, einmaliger Lauf bei parallelen Diensten; keine isolierte Performanceaussage zum Modell. Warnungen (position_ids, überlange Sequenzen während ungekürzter Tokenmessung, ONNX Telemetrie-ID nicht persistent, kein PyTorch im ONNX-Image) verhinderten keinen Lauf. Keine Netzwerkübertragung beobachtet im MiniLM-Container, network none vorgesehen. MiniLM-Stichprobe: CPU 162–180 %, RAM 1.09–1.12 GiB; Host 60.9 °C, throttled=0x0, 6.6 GiB verfügbar, vmstat nach erster Zeile si/so=0. Keine allgemeine Belastbarkeitsgarantie.
## Findings
- RE-F04 Nicol ohne zuordenbare Chunks; Ursache offen.
- RE-F05 Export erfasst bei Klippert/Böttigheimer nur start_index unter den ausgewählten Metadatenfeldern; Seitenzahlen können im Text enthalten sein; andere Metadaten nicht ausgeschlossen.
- RE-F06 Tokenlimit-Überschreitung im Pilot bestätigt; Wirkung einzelner Ursachen auf Ranking nicht isoliert.
- RE-F07 CIC 861 lokal mit Wortlautlücke im Abschnitt zur Beauftragung, Nottaufregel erhalten. Originalfassung/Korrektur separat prüfen; Pilotdaten nicht ändern.
## Entscheidungsvorschlag / AP-RE-03
E5 bevorzugter weiterer Kandidat, keine globale Migration aufgrund dieser Stichprobe. Reine semantische Suche reicht für explizite Referenzen nicht. Nächster kostengünstiger diagnostischer Pilot: lexikalische BM25-Suche und RRF-Fusion mit bereits gespeicherten semantischen Top-10 je Modell. Kein erneutes Embedding nötig; kein Cross-Encoder, kein natives OpenWebUI-Reranking, kein Live-Nachweis. BM25-only und beide Fusionen mit unverändertem Gold vergleichen. Danach bei Nutzen nativen Hybridpfad inkl. RerankCompressor, Fallback und Last separat prüfen. Keine Baseline-Änderung, keine DRS-Freigabe. Geschützte Texte bleiben lokal. 
