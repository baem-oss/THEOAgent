# AP-RE-06a – Abschnittsbezogene Neubewertung: Ergebnis
Stand 10.12.2026. Grundlage: PO-Klarstellung, dass der fachlich richtige Abschnitt (nicht eine bestimmte Seite oder Chunk-ID) das Retrieval-Ziel ist. Bewertungsmethode: docs/testing/AP_RE_06A_SECTION_EVALUATION_2026-12-10.md, Commit 0ac5e7c9e29a66e531f58b528bdcd719dd9610d1.
## Evidenz
PO lieferte die tatsächlichen Top-10-Texte für RE11 und RE12 aus dem bestehenden 256-Token-Reranker-Lauf (AP-RE-05). SE las die gelieferten Texte und glich sie mit Abschnittsregister und Volltext des lokal bereitgestellten Archivs Boettigheimer_THEOBald_MD(1).zip ab. Keine erneute Inferenz, keine Corpus-/Gold-/Indexänderung. Original-PDF nicht unabhängig gegen MD verifiziert. Geschützte Volltexte und Archiv nicht im Repository.
| Query | Chunk | Rang Cross-Encoder | Geeigneter Abschnitt |
|---|---|---:|---|
| RE11 | C00198 | 1 | Grundlegung, 2.1 c) 2) Thomas von Aquin: Vernunftgründe (MD 01a) |
| RE12 | C01515 | 1 | Offenbarungsthema in der Neuzeit, 1.2 b) Offenbarung und Gotteserkenntnis (MD 08) |
| RE12 | C01522 | 4 | Offenbarungsthema in der Neuzeit, 1.2 c) Notwendigkeit übernatürlicher Offenbarung (MD 08) |

RE11 Rang 1 enthält die Abschnittsüberschrift und eine direkte Darstellung des Verhältnisses von Glaube und Vernunft; C00199 und C00200 ergänzen den Abschnitt auf Rängen 10 und 6. RE12 Rang 1 behandelt die Grenzen natürlicher Gotteserkenntnis und die übernatürliche Offenbarung göttlicher Willensbeschlüsse; Rang 4 ergänzt die notwendige Offenbarung der göttlichen Ratschlüsse. Beide Fragen bestehen den Section-Hit-Test bereits bei k=1. Keine vollständige Antwort- oder Quellenlektüreprüfung.

## Ergebnis für den bisherigen Pilot
RE05–10: alle vorab festgelegten Goldgruppen in Top 5 des Cross-Encoders (AP-RE-05, bereits geprüfte Referenzpassagen). RE11/12: geeignete Abschnitte nachgewiesen auf Rang 1. Damit Section Hit@5 und @10 jeweils 8/8 (100 %) für diesen explorativen Pilot, unter Verwendung der bisherigen Referenzpassagen für RE05–10. Keine erneute unabhängige Annotation dieser sechs Fälle. Chunk-Recall@5/10 unverändert .75; andere Metrik, kein technischer Qualitätszuwachs durch Neubewertung. Section Hit misst mindestens einen geeigneten Abschnitt pro Query; keine Garantie vollständiger Evidenz bei komplexen Fragen.

Auch E5-alone hatte laut AP-RE-02 für RE11 C00198 auf Rang 1 und für RE12 C01515 auf Rang 2; MiniLM hatte C00198 auf Rang 2 für RE11. Damit sind die ursprünglichen Chunk-Fehlbewertungen auch dort teilweise als Section Hits einzuordnen. Vollständige Section-Bewertung aller Baselines noch offen; kein Nachweis eines Section-Qualitätsvorsprungs des Cross-Encoders allein aufgrund des Chunk-Recall-Gewinns.

## Konsequenz / SE-Vorschlag
Kein nachgewiesener Bedarf, Böttigheimer wegen RE11/12 neu zu konvertieren oder das Chunking zu ändern. Vorhandene MD-Fassung als mögliche Alternative für strukturierten Zugriff und Quellenlektüre erhalten. Zuerst Section-Hit-Vergleich der vorhandenen Baselines und Bestätigung auf unabhängigen Queries; anschließend prüfen, welche vorhandenen nativen OpenWebUI-Werkzeuge und Einstellungen dieselbe Abschnittsqualität erreichen. Keine allgemeine PDF-Qualitätsaussage, keine Produktionsreife oder DRS:KI-Live-Abnahme, keine Änderung an Requirements-Baseline, Core, main oder Praxiserprobung.
