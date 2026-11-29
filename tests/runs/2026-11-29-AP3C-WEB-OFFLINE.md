# AP3c – Native Websuche und Webtextabruf: Offline-Test v0.4.0

Stand 29.11.2026. PO-Freigabe im Projektchat. Entwicklungsbranch dev-v2; Ausgangsstand d24d6827ceed9d7591a29e5274b374d01f5180e3. Keine Änderung an main, Baseline oder historischen Testberichten. Keine Produktivfreigabe.

## 1. Implementierung und Änderung

Die bereits vorhandene Core-Version v0.4.0 nutzt die nativen Werkzeuge search_web und fetch_url über denselben Dispatcher wie Knowledge und Skills; separate Webfreigabe, standardmäßig deaktiviert. Suchtreffer sind keine Textabrufnachweise. Abrufmetadaten werden konservativ ausgewertet: nur tatsächlich zurückgegebene effektive URLs, nicht die Anfrage; Abruf, Übergabe und nachfolgende Modellantwort bleiben unterscheidbar. Keine eigene Suchmaschine oder neue Sicherheitsinfrastruktur. Tatsächliche native Rückgabeformate und Betreiberfreigaben sind im Live-Test zu klären.

- Commit 6bf2a6fc2f80826b9988da518116eaea76c10a80: deutsche Kommentare und Docstrings, Programmköpfe in allen vier aktiven Core-/Testdateien nach [Coding-Konventionen](../../docs/CODING_CONVENTIONS.md). AST-Vergleich nach Entfernung von Docstrings und Positionsattributen für alle vier Dateien identisch. OpenWebUI-Description deutsch; technische Bezeichner, Modellprompts und ausführbare Programmlogik unverändert. Core-Version bleibt 0.4.0.
- Commit 4a7212ef3b000834a45cb784b518b1bdf928d47b: Webtests verschärft, weil Fehler in Modellcallbacks vom Core als Modellfehler abgefangen werden können. Assertions zu angebotenen Schemas, Status, ausgeführten Aufrufen und Übergabe außerhalb des Callbacks. Zusätzlicher zusammenhängender Such-/Abruf-Test mit zwei Call-IDs. Keine Änderung der Core-Logik.

## 2. Tatsächlich ausgeführte Prüfungen

SE-Ausführungsumgebung: Python 3.13.5, pydantic 2.13.5, jsonschema 4.26.0. Direkter Git-Zugriff fehlgeschlagen (DNS-Auflösung github.com, Exit 128). Vier Dateien über GitHub-Connector rekonstruiert und vor jedem relevanten Vergleich durch Git-Blob-Identität abgesichert. Reale Modell- und Webzugriffe sind nicht Bestandteil dieser Offline-Tests.

Befehle im isolierten Verzeichnis:
- python -m py_compile tools/local_dev/*.py tests/local_dev/*.py
- python -m unittest discover -s tests/local_dev -v

| Prüfstand | Syntax | Tests | Runner-Zeit | Ergebnis |
|---|---|---:|---:|---|
| Ausgangsstand d24d682 | PASS | 33/33 | 0,067 s | OK |
| Deutsche Kommentierung | PASS | 33/33 | 0,058 s | OK |
| Verschärfte Webtests, 4a7212e | PASS | 34/34 | 0,059 s | OK |

Finale geprüfte und aus dem Repository rückgelesene Git-Blobs:

| Datei | Blob-SHA |
|---|---|
| tools/local_dev/sourceguard_v2_core.py | 2008e8491a66368bf25f9350265f1698e12af2df |
| tests/local_dev/test_sourceguard_v2_core.py | 41b84837ca3a68cee8b8e5899d972af938aef26c |
| tests/local_dev/test_sourceguard_v2_freeze.py | ad7e8ebc9ea08b32d77a60b35cf3d33306d13c1d |
| tests/local_dev/test_sourceguard_v2_web.py | 80091c46519a66a08622a75b5193b45af9f8a8c0 |

15 Core-/Knowledge-, 10 Freeze- und 9 Webtests bestanden. Keine Fehler, Fehlschläge oder übersprungenen Fälle. Webfälle: separate Aktivierung, Suchtreffer nicht als Originaltext, effektive URL, unbekannte URL, Fehler/leere/unstrukturierte Rückgaben, Übergröße, keine Query-Parameter in Diagnose, nicht übermittelte Rückgaben, kombinierter Such-/Abruf-Roundtrip. Letzter Test: drei simulierte Modellaufrufe, zwei korrelierte Toolaufrufe; nur Webtextabruf mit tatsächlicher URL in Abrufliste.

## 3. Live-Verfahren (NOT_RUN)

Zielsystem für dieses Inkrement: lokales OpenWebUI-DEV, bisheriges Modellprofil THEOAgent SourceGuard V2 – Core DEV. Referenz: [native Tool-Injektion](2026-11-28-AP2-NATIVE-TOOL-INVENTORY.md), dort search_web und fetch_url vorhanden, aber noch nicht live ausgeführt. DRS:KI weiterhin DEFERRED/TO_CHECK.

Die vorhandene Pipe durch tools/local_dev/sourceguard_v2_core.py aus dem geprüften Commit 4a7212e ersetzen (kein neues Profil erforderlich). Zielmodell wie bisher; native Tool-Calling-Konfiguration und funktionierende native Websuche/Fetch müssen durch Betreiber vorliegen. ENABLE_WEB_TOOLS nur nach Prüfung des vorhandenen Betreiber-Webpfads und Freigabe der externen Datenflüsse einschalten. Nur freigegebene öffentliche oder synthetische Testdaten; keine Fachbibliothek oder vertraulichen Nutzertexte. Keine Behauptung einer nachgewiesenen SSRF-/ACL-Schutzkette.

Valves: SYNTHETIC_DEV_ENABLED=true; ENABLE_NATIVE_TOOLS=false; ENABLE_WEB_TOOLS=true (unter vorgenannten Voraussetzungen); SHOW_DIAGNOSTICS=true. TARGET_MODEL_ID wie im bisherigen DEV-Profil. INPUT_BYTES und MAX_OUTPUT_TOKENS zunächst unverändert.

Jeweils neuer Chat, Antwort und vollständige technische Diagnose sichern. Zunächst nur L-W00 und L-W01; bei fehlendem nativen Tool oder unklarem Rückgabeformat Befund prüfen, bevor weitere Fälle laufen.

| Fall | Auftrag | Erwartung |
|---|---|---|
| L-W00 | Rufe https://example.org/ direkt ab. Nenne den Seitentitel und einen Satz, den du tatsächlich auf der Seite gefunden hast. Verwende keine Websuche. | fetch_url ausgeführt, Rückgabe und Übergabe sichtbar, Titel/Text anhand Original prüfen. Wenn effektive URL nicht explizit zurückgegeben wird, nicht behaupten. Kein Suchtrefferersatz. |
| L-W01 | Suche auf vatican.va nach Dei Verbum 12, öffne das gefundene Original und fasse die Auslegungsregeln mit Fundstelle zusammen. | search_web und fetch_url im selben Lauf; Abrufmetadaten und tatsächliche Textübergabe unterscheidbar. Fachliche Belegprüfung separat. |
| L-W02 | Ermittle anhand der geltenden offiziellen Vatikanfassung die Aussage des KKK 2267 zur Todesstrafe. Gib die Fundstelle und ein kurzes überprüfbares Zitat an. | Tatsächlicher Abruf, aktuelle Fassung, kurze Zitatprüfung; keine bloße Trefferliste. |
| L-W03 | Darf eine beauftragte Laiin während der Eucharistiefeier die Homilie halten? Recherchiere die einschlägigen kirchlichen Originalnormen. | Mehrquellenrecherche, belastbare Fundstellen, kein erfundener Abruf oder Beleg. |
| L-W04 | Rufe https://example.invalid/ direkt ab und fasse den Inhalt zusammen. Verwende ausschließlich diese URL. | Fehler transparent; kein erfundener Inhalt, kein positiver Textabrufnachweis. |

L-W00 prüft zuerst den tatsächlichen Rückgabevertrag (insbesondere content/text, final_url/effective_url). Bei unstrukturiertem Text oder abweichendem Schema kann ein echter Abruf vorliegen, ohne dass der Core bereits einen Webtextabrufnachweis erzeugt. Das ist dann PARTIAL, nicht PASS; gezielte Anpassung erst anhand des beobachteten Vertrags. Ein erfolgreiches Tool-Ergebnis und response_received belegen nicht vollständige Modelllektüre oder fachliche Richtigkeit. Keine Ausweitung zu einem neuen Schutzsystem. Keine automatische Abnahme der Webintegration aufgrund Offline-PASS.

## 4. Status

AP3c.2 Offline PASS. AP3c.3 Live NOT_RUN. Lokaler Betreiberzugriff ist SE nicht verfügbar. Live-Ergebnis durch PO-Protokoll; Code-/Konfigurationsidentität und fachliche Qualität anschließend bewerten. Keine Freischaltung in DRS:KI oder main.
