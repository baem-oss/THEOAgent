# AP-RE-04 – Kandidatengewinnung: Ergebnis 10.12.2026
Quelle: PO-Terminalausgabe des lokalen Laufs unter /zfspool/Development/THEOAgent/retrieval-benchmark. Runner f1867bfebdc96e6190423b53d73efd869951de17. Selbsttest PASS (normalization, scope, BM25, coverage); vollständige Ausgabe meldet erfolgreiche Ausführung einschließlich Frozen-input-, Dense-Metrik- und Raw-BM25-Baseline-Prüfung. Kein direkter Homeserver-Zugriff des SE. 5852 Chunks, 8 unveränderte Queries, gleicher Goldstandard wie AP-RE-02/03.
## Verfahren
Raw BM25 wie AP-RE-03. Normalisiert: NFKC, Soft-Hyphen entfernen, bestimmte Worttrennungen am Zeilenende zusammenführen, casefold, Wort-/Zahlentokens ohne Satzzeichen/Unterstrich; Chunks ohne Termübereinstimmung ausgeschlossen (zusätzlicher Unterschied zur Raw-Baseline). Scoped: Filter der global bewerteten normalisierten Liste auf ausdrücklich genannte Autoren Klippert/Böttigheimer (nur RE09/11), keine Neuberechnung der IDF. Kein Gold zur Scope-Bildung. Dense E5-Top-10 unverändert aus AP-RE-02; keine neue Inferenz. Union ungerankt, kein finaler Recall@10. Kein nativer OpenWebUI-Test.

| Variante | Lexikalischer Recall | Union E5-10 | Mittlere Union-Größe |
|---|---:|---:|---:|
| raw_10 | .5000 | .6250 | 17.0 |
| raw_30 | .5000 | .6250 | 35.9 |
| raw_70 | .5625 | .6875 | 75.1 |
| normalized_10 | .6250 | .7500 | 16.8 |
| normalized_30 | .6875 | .8125 | 35.4 |
| normalized_70 | .6875 | .8125 | 73.5 |
| scoped_10 | .6250 | .7500 | 16.6 |
| scoped_30 | .6875 | .8125 | 35.4 |
| scoped_70 | .6875 | .8125 | 73.5 |

## Sollränge (je Goldgruppe)
| Query | Raw | Normalisiert | Scoped | Scope aktiv |
|---|---|---|---|---|
| RE05 | 1 | 1 | 1 | nein |
| RE06 | 3 | 7 | 7 | nein |
| RE07 | 1, 2 | 1, 2 | 1, 2 | nein |
| RE08 | 1 | 1 | 1 | nein |
| RE09 | 4974 | 4 | 4 | ja |
| RE10 | 2182 | 1761 | 1761 | nein |
| RE11 | 210, 52 | 319, 20 | 277, 18 | ja |
| RE12 | 538 | 817 | 817 | nein |

Union der ursprünglichen drei Top-10-Listen (BM25, MiniLM, E5): .75 bestätigt. Normalized_30 + E5-10: RE05–10 vollständig, RE11 zur Hälfte, RE12 null. 8/10 Goldgruppen insgesamt, Macro .8125 (nicht 81.25 % aller relevanten Corpusstellen). Normalisierung +12.5 Prozentpunkte lexikalisch bei k=10; einzelne Ursachen nicht isoliert, Raw-Ränge können Nullscore-Ties enthalten. Top30 statt 70 bevorzugt wegen gleicher gemessener Abdeckung und deutlich geringerer Kandidatenzahl. Expliziter Scope verbessert keine der untersuchten Recall-Metriken; nur zwei Queries betroffen. RE06 Rangverschlechterung; RE11/12 bleiben teilweise/ganz ungelöst.
## SE-Vorschlag
AP-RE-05: zunächst vorhandenen BA-Gutachter DE/EN Cross-Encoder auf exakt normalized_30 + E5-10 Kandidaten (max 40, Mittel 35.4) prüfen, Vergleich mit BM25-only, E5-only und RRF derselben Kandidatenlisten; Recall@5/10, MRR@10, Laufzeit und verbleibende Trunkierung messen. Candidate ceiling .8125. Keine zusätzliche Infrastruktur und kein erneutes Embedding nötig. Bestehende Adapter und Modellartefakte vor Implementierung verifizieren. Danach gezielte Diagnose der nicht enthaltenen Fundstellen RE11/12 (Query/Quellenerschließung, ggf. Chunking). Keine Goldänderung; unabhängige Bestätigung nach explorativer Optimierung. Kein Beleg für Produktionsreife, globale Konfigurationsmigration oder Übertragbarkeit auf DRS:KI. Keine Änderungen an Core/Baseline/Praxiserprobung. Geschützte Texte bleiben lokal.
