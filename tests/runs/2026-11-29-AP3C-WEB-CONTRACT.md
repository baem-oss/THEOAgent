# AP3c – Rückgabevertrag und Core v0.4.3

29.11.2026. PO-Live-Protokolle, lokales OpenWebUI v0.11.4.

- L-W00-R4: fetch_url, 171 Zeichen, plain_text, returned, executed/submitted/response_received true, 2 Modellaufrufe, 1 Werkzeugaufruf, 1764.8 ms. Inhaltlicher Befund unverändert; bisheriger technischer Nachweis PARTIAL.
- L-W04: example.invalid, JSON-Objekt mit error: str, 80 Zeichen, tool_error; 2 Modellaufrufe, 1 Werkzeugaufruf, 2064.6 ms. Keine erfundenen Inhalte. PASS.
- Originalcode geprüft: https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py, Blob d80884d1cdd4ac4639e0f637f3ce5bc342859278, fetch_url: extrahierter Text, leerer String bei fehlendem Inhalt, JSON-Fehler bei Exception, optionaler Kürzungsmarker. Effektive URL nicht zurückgegeben.

## Änderung und Prüfung

PO-Freigabe im Chat. Basis 72403d867f4be06dc43e8e42bb93acf1c0aff4c7. Freitext als technische Textlieferung gemäß diesem versionsgebundenen Vertrag erfassen; angefragte URL separat, keine effektive URL oder fachliche Originallektüre behaupten. Kürzungsmarker ausweisen. Unbekanntes JSON weiterhin konservativ behandeln. Keine Architekturänderung.

Lokale Ausgangsblobs stimmen mit Repository überein. py_compile PASS; python -m unittest discover -s tests/local_dev -v: 47 Tests, 0.078 s, OK. Freitext-Test an bestätigten Vertrag angepasst, zwei zusätzliche Tests (nativer JSON-Fehler, Kürzungsmarker). Kein Live-Test v0.4.3. Restrisiko: andere Plattformversionen oder abweichende Wrapper können andere Rückgabeverträge haben; auch eine Textlieferung belegt weder HTTP-Status noch Vollständigkeit noch fachliche Gültigkeit.

Nächster Live-Test L-W01: Suche nach Dei Verbum 12 auf vatican.va, Original öffnen, Auslegungsregeln mit Fundstelle zusammenfassen. Websuche im neuen Chat aktivieren. Suchtreffer allein reichen nicht. Nativen Such- und Fetch-Aufruf, Textlieferung und fachliche Belegtragfähigkeit getrennt prüfen. L-W04 nach Änderung erneut prüfen. main und Baseline unverändert.
