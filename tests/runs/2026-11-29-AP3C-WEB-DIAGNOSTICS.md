# AP3c – L-W00: fehlende Webwerkzeuge und Diagnose v0.4.1

29.11.2026, PO-Live-Protokoll und Screenshot aus lokalem OpenWebUI. Ausgangsstand 0fe8d56171974d627d11adfb7cf95eb0cb286302. Kein direkter SE-Zugriff auf die Instanz.

## L-W00 v0.4.0: FAIL

Auftrag: direkter Abruf von https://example.org/, ohne Suche. Antwort nennt fehlenden direkten HTTP-Abruf und erfindet keinen Inhalt. Diagnose: Version 0.4.0, available_tools [], model_calls 1, tool_calls 0, status COMPLETED, reason stop, duration_ms 2082.0. Kein Webabruf. PO-Screenshot: SYNTHETIC_DEV_ENABLED und ENABLE_WEB_TOOLS aktiviert, ENABLE_NATIVE_TOOLS deaktiviert, SHOW_DIAGNOSTICS aktiviert. Tatsächlicher Laufzeitwert und Werkzeug-Injektion nicht nachgewiesen. Pipe ist kein separat angelegtes Workspace-Modell. Ursache nicht bestätigt.

## Diagnoseänderung

Commit 78decf4e3e22b6ea98e03657438f04ec3e917c0b, Core v0.4.1. Bei aktivierter Diagnose Laufzeit-Valves, Anzahl und Namen injizierter Werkzeuge (maximal 100 übliche technische Namen), akzeptierte Namen und feste Ablehnungsgründe ausgeben. Gleiche Schemaprüfung wie Dispatcher; keine Lockerung der Werkzeugfreigabe, keine Rohargumente, Schemata oder Ergebnisinhalte im Inventar. Fachlogik unverändert. Deutsche Kommentare, neuer Test mit Programmkopf. Keine Fehlerursache vorweggenommen.

## Offline-Prüfung

Lokal vorhandene vier Ausgangsdaten anhand Git-Blob-SHA mit dem verifizierten Repository-Stand abgeglichen. Python 3.13.5, pydantic 2.13.5. py_compile für Core und vier Testdateien PASS; python -m unittest discover -s tests/local_dev -v: 38 Tests in 0.088s, OK (34 bestehende, 4 neue). Neue Tests: fehlende/deaktivierte Werkzeuge, sieben Schemaablehnungsgründe, akzeptiertes Werkzeug ohne Nutzdaten im Inventar, Pipe-Einstieg mit simulierter Plattform. Kein echter Webzugriff oder Plattformtest. Git-Transport DNS-Fehler, Commit über Connector; Tree-Blobs stimmen mit getesteten lokalen Blobs überein, Branch-Head verifiziert.

- tools/local_dev/sourceguard_v2_core.py: b5a59af76e47b625194feab6f6aff5eae8e771dc
- tests/local_dev/test_sourceguard_v2_freeze.py: d6ed0298e130af4fb76da3160ae2baa11c7489ee
- tests/local_dev/test_sourceguard_v2_diagnostics.py: 9e3328ca51b31401da845993cef8ef4328f41455

## Nächster Live-Lauf: NOT_RUN

Bestehende Pipe mit v0.4.1 aktualisieren, gleiche Valves, neuer Chat, gleicher L-W00-Auftrag. tool_inventory auswerten: web_enabled false = Laufzeitkonfiguration; not_injected = Werkzeug nicht übergeben; andere Ablehnungsgründe = Schnittstellen-/Schemaprüfung; accepted_names und available_tools vorhanden = tatsächlichen Abruf prüfen. Keine weitere Architekturänderung ohne Befund. AP3c Live offen, main und Baseline unverändert.
