# AP3c – Native Webwerkzeuge: L-W00-R1 bis R3 und Core v0.4.2

Stand: 29.11.2026. Grundlage: vom PO im Projektchat übermittelte Live-Protokolle aus dem lokalen OpenWebUI. Kein direkter SE-Zugriff auf die Instanz.

## Live-Befunde v0.4.1

- L-W00-R1: 36 injizierte Werkzeuge, search_web und fetch_url nicht injiziert, Web-Valve aktiviert. 1 Modellaufruf, 0 Toolaufrufe. Keine Schemaablehnung der beiden Webwerkzeuge. FAIL.
- L-W00-R2: 38 Werkzeuge injiziert, beide Webwerkzeuge akzeptiert, 1 Modellaufruf, 0 Toolaufrufe. Modell beruft sich fälschlich auf vorherige Diagnose. Werkzeugbereitstellung nachgewiesen, Abruf FAIL.
- L-W00-R3 (neuer Chat): fetch_url, executed/submitted/response_received true; 2 Modellaufrufe, 1 Toolaufruf. Tool-Rückgabe 171 Zeichen, status returned, read.kind web_read, returned leer. Core-Gesamtdauer 2188 ms. Antwort nennt Example Domain und den Satz „This domain is for use in documentation examples without needing permission.“ Nativer Kommunikationspfad PASS, Provenienznachweis PARTIAL. Effektive URL und Rückgabeformat anhand des vorliegenden Protokolls nicht nachgewiesen. Frühere Chatdiagnosen als mögliche Ursache der Modellfehlentscheidung R2, nicht unabhängig kausal verifiziert.

## Änderung v0.4.2

PO-Freigabe im Projektchat. Ausgangscommit c79b2db8e05be07302dc409f197ea3552e6c67c1. Commit 34624cf378c4aebc84a7155f35f0b2945a091d68 auf dev-v2.

- Webdiagnose unterscheidet nicht als JSON dekodierbaren Freitext, JSON-String, -Objekt, -Array und sonstige JSON-Skalare. Bei Objekten technische Feldnamen und Typen begrenzt ausweisen; keine Feldwerte oder Rohtexte.
- Nicht bestätigte, nichtleere Rückgaben gesondert ausweisen, sofern an das Modell übermittelt und Antwort empfangen. Kein positiver Originaltextnachweis allein aufgrund von Freitext. Angefragte URL separat, sofern ohne Zugangsdaten, Query und Fragment darstellbar. Effektive URL nicht erfinden.
- Eindeutig erkennbare abschließende technische JSON-Diagnosen früherer Assistentenantworten vor Modellübermittlung entfernen; Nutzertexte, fachliche Antworten und Abrufhinweise erhalten. Keine Änderung der Freeze-Statusführung. Neues Rückgabehinweisformat bei Arbeitsfassungsübernahme berücksichtigen.
- Deutschsprachige Kommentare und Programmköpfe; bestehende Schnittstellenbezeichner unverändert.

## Offline-Prüfung

Syntaxprüfung: PASS. Python 3.13.5, pydantic 2.13.5. Befehl: python -m unittest discover -s tests/local_dev -v. 45 Tests in 0.074s, OK. 38 bestehende und 7 zusätzliche Tests. Neue Tests: Freitext einschließlich möglicher Fehlermeldung, JSON-Rückgabeformen, strukturierte Rückgabe, nicht übermittelte Rückgabe und vertrauliche URL-Parameter, leerer Freitext, Bereinigung historischer Diagnose am Modellübergang, Übernahme einer Arbeitsfassung ohne unbestätigten Webhinweis. Ein bestehender Test wurde entsprechend der neuen Kennzeichnung von Freitext angepasst; Erfolgsnachweis weiterhin nicht zulässig.

Lokal rekonstruierte Ausgangsdateien anhand Git-Blob-SHA geprüft. Direkter Git-Transport aufgrund DNS-Auflösung fehlgeschlagen; GitHub-Connector verwendet. Tree-Blobs und Branch-Head gegen lokal getestete Dateien verifiziert:

- tools/local_dev/sourceguard_v2_core.py: 73e1da8a06f16bf4a9f23797b9e73bdf006db081
- tests/local_dev/test_sourceguard_v2_core.py: 41b84837ca3a68cee8b8e5899d972af938aef26c
- tests/local_dev/test_sourceguard_v2_diagnostics.py: c64496509657aad9890fc50eb15849575502cdc2
- tests/local_dev/test_sourceguard_v2_freeze.py: 77f70f1ff518aa4298e0fba1aa670776a74c88d1
- tests/local_dev/test_sourceguard_v2_web.py: abe1185721ac3d278c6b32a3e159063775a641bb
- tests/local_dev/test_sourceguard_v2_web_format.py: 2e6f385401626f611b84f984da7094d10e52a891

## Nächster Live-Test: L-W00-R4 (NOT_RUN)

v0.4.2 installieren, Valves unverändert, Websuche im neuen Chat aktivieren. Identischer Direktabruf von https://example.org/ ohne search_web. Vollständige Antwort einschließlich JSON-Diagnose auswerten, insbesondere read.response_format, gegebenenfalls response_fields, unverified_text_chars und returned. Kein unbekanntes Format als Originaltext bestätigen. Anschließend gezielte Wiederholung im selben Chat zur Prüfung der Kontextbereinigung, sofern erforderlich; beobachtetes Modellverhalten ist kein unmittelbarer Beweis der tatsächlich gesendeten Nachrichten. L-W01 erst nach Bewertung des Rückgabevertrags.

AP3c nicht abgeschlossen. Keine Produktivfreigabe. main und Requirements-Baseline unverändert.
