# AP01 – SE-Disposition und PO-Arbeitsfreigabe

07.12.2026. PO „ok, go“ auf den konkreten ersten Prototyp v0.1.0: QE-Original archivieren, Testartefakte für Core 0.4.7 bereinigen, separater Entwicklungsbranch, isolierte Probe und Offline-Tests, lokale Installation vorbereiten. Keine Freigabe zur Änderung von Core, Baseline, Praxiserprobung oder Produktivbetrieb. Keine Live-/Provideraufrufe durch SE.

| Finding | Disposition |
|---|---|
| AP01-01 | Direkter Zugriff statisch plausibel; Live-Nachweis offen. |
| AP01-02 | Akzeptiert: explizite Referenzen lösen implizite Rechtsfragen nicht. |
| AP01-03 | Akzeptiert; Produktinterventionen und Baseline gesondert durch PO entscheiden. |
| AP01-04 | Prioritär: Scope auch im bestehenden Modellpfad untersuchen; keine ungeprüfte Produktänderung. |
| AP01-05 | Argumentvalidierung einschließlich Verbot gebundener Parameter wiederverwenden. |
| AP01-06 | Teilweise: Literal vermeidet Regex-Zeitbudget, nicht garantiert gleiche Treffer; Fehlerlänge ist nur Indiz. |
| AP01-07 | Korrektur: read_metadata erfasst id bereits; Auswertung und showing_lines prüfen. Herkunft später. |
| AP01-08 | Gemeinsamer Executor erst bei Core-Revision; Probe separat. |
| AP01-09 | DRS-Integration nur nach Betreiberklärung. |
| AP01-10 | Werkzeugfreigabe des Betreibers nicht umgehen; vor Live-Test explizite Freigabe/Modus klären. |
| AP01-11 | Semantische Suche später, Embedding-Datenfluss vorab klären. |
| AP01-12 | Zeitgrenzen im Probe-Pfad; Produktänderung gesondert. |
| AP01-13 | Vier veraltete Valve-Zuweisungen und drei Versionsasserts korrigieren; Regression tatsächlich ausführen, nicht behaupten. |
| AP01-14 | Nur technischer Abruf, keine neue Fachabnahme; R04-Orakel offen. |
| AP01-15 | IDs zur Laufzeit aus explizit freigegebener Sammlung auflösen. |

Erster Umfang: Can. 861, 983, 1386, 1753; synthetische Fremddatei. Inventar tatsächlich erheben, keine historische Zahl voraussetzen. Zwei gleiche Hashes sind nur Wiederholbarkeit, kein allgemeiner Determinismusbeweis. Upstream-Scope und Probe-Sperre getrennt beurteilen. Keine Rohtexte, kein Modell, keine Embeddings, keine Websuche. Kalender und semantische Suche auf spätere Stufe verschoben. G-03, DRS-Integration, formale Abnahme bleiben offen.
