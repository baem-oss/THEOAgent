# Abschluss der lokalen Retrieval-Optimierung – 11.12.2026

**Status:** Lokales Entwicklungsarbeitspaket abgeschlossen mit dokumentierten Einschränkungen; keine fachliche Gesamt-Abnahme, keine DRS:KI-Live-Freigabe, keine Produktionsfreigabe. Der PO hat am 11.12.2026 entschieden, die weiteren lokalen Testreihen einzustellen und die technische Vorbereitung der Praxiserprobung fortzuführen. Offene lokale Testfälle werden nicht als bestanden gewertet.

## Entscheidung und Evidenz

- [Bestandsaufnahme](AP_RE_01_BESTANDSAUFNAHME_2026-12-10.md): vorhandene OpenWebUI-/Chroma-Architektur beibehalten.
- [AP-RE-06b](../../tests/runs/2026-12-10-AP-RE-06B-SECTION-COMPARISON.md) und [AP-RE-07](../../tests/runs/2026-12-10-AP-RE-07-CONFIRMATION.md): auf 16 kleinen, nicht repräsentativen Offline-Testfragen Section Hit@5 E5 12/16, normalisiertes BM25 13/16, normalisiertes RRF 16/16. Die kombinierten Offline-Rankings sind nicht mit der nativen OpenWebUI-Implementierung gleichzusetzen. Ein zusätzlicher Cross-Encoder ist anhand der erhobenen Daten nicht erforderlich.
- [AP-RE-08 Migration](../../tests/runs/2026-12-11-AP-RE-08-OPENWEBUI-MIGRATION.md): lokales E5-Modell und Präfixe eingerichtet, Neuindexierung durchlaufen. Alle 108 theologischen Dateien besitzen zuordenbare Chunks (44.841); Formate erhalten (27 PDF). Das beweist keine vollständige Textabdeckung. PA-Bestand außerhalb der vereinbarten Qualitätsprüfung; BA-Gutachter-Referenzgutachten nicht gesondert geprüft.
- [Profilupdate](../../tests/runs/2026-12-11-AP-RE-08-PROFILE-UPDATE.md): beide lokalen THEOAgent-Profile Core 0.4.7 / Prompt 0.5.3 / neun Skills; native API-Verifikation PASS. Unterschiedliche Zielmodelle erhalten.
- [RE19 Live](../../tests/runs/2026-12-11-AP-RE-08-RE19-NATIVE.md): Hybrid-Abruf scheitert an ChromaDB/SQLite (too many SQL variables); reine E5-Suche liefert verwertbare Treffer (237 ms im einzelnen Werkzeugaufruf), anschließend grep und zwei gezielte Originaltextabrufe. Fachlicher Abschnitt inhaltlich getroffen, Quellenreferenz und Sekundärzitat-Zuordnung unvollständig. Kein Nachweis aller Belege anhand konkreter Werkzeugrückgaben. Webtools in beiden vorliegenden Läufen freigegeben, im zweiten nicht aufgerufen. Kein streng kontrollierter A/B-Vergleich.

## Empfehlung für die Praxiserprobung

Native SentenceTransformers-Engine, intfloat/multilingual-e5-small, Query-/Passage-Präfixe jeweils mit abschließendem Leerzeichen, Hybrid aus, Top-K 5, kein separater Reranker; vorhandene Chunk-Größe 1000 und Überlappung 100, Tika, Originalformate unverändert. Modellgesteuertes query/list/grep/view-Verfahren und SourceGuard beibehalten. Webtools ausschließlich nach Betreiberfreigabe für den vorgesehenen Datenfluss. Kein zusätzlicher Retrieval-Dienst, keine allgemeine PDF-Konvertierung, kein Datenbankwechsel oder lokaler Patch als Voraussetzung der Erprobung.

Installationsanleitung im Branch Praxiserprobung ergänzt und verifiziert: [886ecfd2](https://github.com/baem-oss/THEOAgent/commit/886ecfd2ad8ae03d8cd9204b521af7047ea5eeea). Dies ist eine technische Empfehlung, keine verbindliche Änderung der Requirements-Baseline. Softwarekomponenten und Anwenderunterlagen unverändert; main nicht geändert.

## Übergabe und offene Punkte

| Punkt | Zuständigkeit / Status |
|---|---|
| DRS:KI-Version, Embedding-Modell, Präfixe, Extraktion, Index-Backend, Berechtigungen und Auswirkungen globaler Einstellungen feststellen | Betreiber / offen |
| Geeignete Retrieval-Konfiguration gemeinsam bestätigen; bei Modell-/Präfixwechsel vor Reindex sichern, native Embedding-Funktion prüfen, betroffene Indizes neu aufbauen und Dateiabdeckung prüfen | Betreiber / offen |
| Fachbibliothek und Modellprofil gemäß Erprobungsanleitung bereitstellen | Betreiber / SE / offen |
| Technische Funktionsprüfung im tatsächlichen DRS:KI-Zielsystem einschließlich gezieltem Originaltextabruf und zugelassener Websuche | Betreiber / SE / offen |
| Weitere lokale Retrieval-Qualitätstests und Thinking-Vergleich | PO-Entscheidung: zurückgestellt, nicht bestanden erklärt |
| Native Hybrid-Einschränkung | Bekannter Fehler; Upstream-Lösung nicht recherchiert/verifiziert, kein Patch vorgesehen |
| Lokaler endgültiger Konfigurationsstand nach Diagnose | Hybrid aus laut Test 2; nachfolgende Persistenz nicht separat abgefragt. Webtools in letzter Diagnose aktiv. Keine weiteren Serveränderungen vorgenommen. Sicherungen vorerst behalten. |

Die Übertragbarkeit auf DRS:KI und die Eignung für den Probebetrieb müssen vor Freischaltung auf dem Zielsystem bestätigt werden. Die fachliche Evaluation im Probebetrieb bleibt Gegenstand eines eigenen Arbeitspakets.
