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
