# AP01 – Retrieval-Probe v0.1.0 (nur lokales DEV)

Basis Core 0.4.7 (Blob ef5de029); keine Änderung an Core, Baseline oder Praxiserprobung. Die Probe enthält die unverändert kopierten Core-Helfer (auf drei Werkzeugnamen begrenzt) prepare_tools, validate_args und redact; keine Abhängigkeit von einer separat importierbaren Core-Function.

## Installation / Voraussetzungen

1. OpenWebUI-Version 0.11.4 und zugelassenen lokalen Datenfluss prüfen. Probe als neue Pipe-Function aus `tools/local_dev/theoagent_retrieval_probe.py` anlegen. Nur isoliertes Testprofil mit Zugriff für einen ausdrücklich freigegebenen Nicht-Admin-Testbenutzer; nicht mit Testanwendern teilen. Native Knowledge-Tools aktivieren; ENABLE_KB_EXEC aus. Keine Websuche, kein RAG/Embedding durch die Probe, keine Anhänge, keine Hintergrund-/Titelgenerierungsaufgaben oder externen Filter/Provider auf diesem Profil; mögliche Verarbeitung vor der Pipe separat prüfen.
2. Dieselbe autorisierte Fachbibliothek zuweisen. In den Valves KNOWLEDGE_ID auf die konkrete Sammlung setzen, in der die CIC-IV/VI-Teildateien liegen. FOREIGN_TEST_FILE_ID optional: ID einer ausschließlich synthetischen Datei einer NICHT zugeordneten Sammlung, die der Testbenutzer lesen darf. Kein Zugriff auf reale Fremddaten testen. OPERATOR_APPROVED nur nach ausdrücklicher Betreiberfreigabe einschalten; Werkzeugfreigabe-Modus full erforderlich, ask wird nicht umgangen. Probe verweigert Admin-Aufrufe.
3. Als Nicht-Admin in neuen Chats exakt `Can. 861`, `Can. 983`, `Can. 1386`, `Can. 1753`, `scope-test` eingeben; je zweimal. Erwartung: drei erfolgreiche Abrufe, kontrolliert not_found (nur im Split-Bestand), scope-test pass/blocked_scope ohne View-Aufruf. Bei fehlender Injektion oder Binding keine Umgehung, Status melden. Nur JSON-Ergebnisse ohne Rohtext zurückmelden.

## Offline-Tests

```sh
python -m pip install -r tests/local_dev/requirements.txt
python -m unittest discover -s tests/local_dev -p 'test_*.py' -v
```

## Grenzen

Fester technischer Testpfad, kein allgemeiner Quellenresolver. Nur native Builtin-Callables mit erwarteter tool_id, gebundenem Nicht-Admin und Modell-Sammlung. Nur eine explizit dem Modell zugeordnete Sammlung; maximal 200 Dateien und 100 Zeilen pro Split-Datei. Bei unvollständiger/mehrdeutiger Evidenz Abbruch. Keine Bibliothekstexte, keine Datei-IDs in Ausgabe; Hash über den aus der gelieferten Textfassung ausgeschnittenen Canon-Bereich, nicht über die Originaldatei. Gleiche Hashes nur Wiederholbarkeit. Dateizugehörigkeit wird pro Lauf aus autorisierter Sammlung erhoben; kein allgemeiner ACL-Nachweis. Scope-Test zeigt die eigene Sperre, nicht das ungeschützte Upstream-Verhalten. Externe Modellaufrufe der Umgebung vor/nach der Pipe nicht mit dem Zähler model_calls_by_probe verwechseln. Keine DRS-Freigabe, keine fachliche Abnahme, Kalender und semantische Suche ausstehend.

## Ausgeführte Offline-Prüfung (07.12.2026)

- Getesteter Commit: `ffe445f836e8ed2c6294ba4fc59645319e70ecfe`, GitHub Actions [Run 47888434845](https://github.com/baem-oss/THEOAgent/actions/runs/47888434845), Job 146871767390, Schlussstatus success.
- Ubuntu 24.04, Python 3.13.5, Abhängigkeiten aus tests/local_dev/requirements.txt; vollständiges unittest discover. Log: Ran 100 tests in 0.137s / OK; 82 bestehende Tests (74 SourceGuard + 8 native Probe-Tests) und 18 neue Retrieval-Probe-Tests. Keine Tests übersprungen; keine Produktiv- oder Provideraufrufe durch diese Tests.
- AP01-13: ausschließlich vier veraltete Valve-Zuweisungen entfernt und drei Versionsasserts auf 0.4.7 korrigiert (Commit 199897b); Core-Blob ef5de029cd751bd961efd15c6adb34f95854345b unverändert. Kein Eingriff in Sicherheits- oder fachliche Assertions.
- Erster CI-Lauf 47888023192 scheiterte an fehlendem Python 3.13.5 für Ubuntu 26.04, nicht an ausführbaren Fachtests; nach Runner-Pin Teilregression und anschließend vollständige Regression erfolgreich. CI-Workflow nur für dev-retrieval-probe, read-only Token; nur synthetische Offline-Tests.
- QE-Originalbyteidentität: Git-Blob 88c54619559013d87a706ad9f20e097c315c68fb, SHA-256 5283acd74676c8b13a2368899fc322d59fff31687bd54f62b0782dec28b155bb.
- Installations-/Integrationstest in realem OpenWebUI: NOT_RUN. Keine Aussage über tatsächlich installierten Knowledge-Bestand, Werkzeugbindung, DRS:KI oder tatsächliche Scope-Auswirkung im bestehenden Produktpfad. Scope-Sperre der Probe offline nachgewiesen; ungeschütztes Upstream-Verhalten separat nur mit freigegebenen synthetischen Testdaten prüfen. G-03 und Betreiberfreigabe bleiben Voraussetzungen.
