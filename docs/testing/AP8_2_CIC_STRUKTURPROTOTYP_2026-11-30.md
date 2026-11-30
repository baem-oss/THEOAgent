# AP8.2 – CIC-Strukturprototyp v1.0

Datum: 30.11.2026. PO-GO zur begrenzten Umstrukturierung von Buch IV und VI. Gemma bleibt gesetzt; kein weiterer Modellvergleich (siehe [AP4](../../tests/runs/2026-11-29-AP4-MODELLVERGLEICH.md)). Core-Freeze bleibt bestehen. Fortsetzung der [Timeout-Diagnose](AP8_2_CIC_TIMEOUT_2026-11-30.md).

## Anlass und Hypothese

R03 nach Skill-Fix A0/A1/A2 FAIL, Pipezeiten 22,6514 / 28,9205 / 24,7443 s, zwei grep-Fehler mit 51 Zeichen und ~2,56 s, keine einschlägige Strafnorm nachgewiesen. A2: Buch IV und VI, jeweils Offset 0 und 10000 Textzeichen. PO-Traces; kein erneuter Abgleich dieser Fehler mit Serverlogs. Keine Verbesserung durch bisherige Prompt-/Skill-Iterationen nachgewiesen.

OpenWebUI v0.11.4: [view_knowledge_file](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py#L2863-L2982) liefert im Zeilenmodus ohne end_line 100 Zeilen; beobachteter Standardabruf im Zeichenmodus 10000 Zeichen. Hypothese: thematisch benannte, kurze Dateien verbessern Dokumentenauswahl und reduzieren die Folgen ungezielter Leseaufrufe. Kein Anspruch auf Beseitigung des Regex-Timeouts oder automatische Rechercheaktivierung.

## Umsetzung

Reproduzierbares Standardbibliothek-Skript [cic_split_prototype.py](../../tools/local_dev/cic_split_prototype.py), Commit 0eadcba32010978490af87f966c0017688eca4d4, Blob 141e668af5b449e9bd92ba1b1894bfa2c2d20a7b (mit lokal ausgeführter Datei identisch). Keine Änderungen an Core, Systemprompt v0.5.2, Skills, Katalog, Crawler oder Requirements. Volltexte und ZIP werden nur dem PO als lokales Artefakt übergeben, nicht ins Repository eingestellt.

Eingabe CIC_MD_v1_4.zip, SHA-256 4cf5c90c2731b07406d0f43088a0fa2f70a65e9705b079c223cc30300f3f8133. Reale Titelgrenzen aus Markdown und zwischengespeicherten vatikanischen HTML-Seiten; 84 HTML-Dateihashes für Buch IV/VI gegen v1.4-Manifest geprüft. Kurze thematische Labels sind redaktionelle Metadaten, keine amtlichen neuen Titel. Fortsetzungen übernehmen vorhandene Gliederungsüberschriften, Quellen-URL und Abruf-/Fassungsinformationen. Technische Teilung nach Titel und vollständigen Canon-Grenzen, vorhandene Abschnittsgrenzen bevorzugt, maximal 100 Zeilen (split newline) und 10000 Zeichen inkl. Metadaten.

| Buch | Canones | Dateien | Rekonstruktion |
|---|---:|---:|---|
| IV | 420 | 42 | byteidentisch |
| VI | 89 | 30 | byteidentisch |

Ausgabe CIC_Prototyp_B04_B06_v1_0.zip, SHA-256 0e8d894ca477d229fa726e4f5e4cd7168bc1ee0a363b51e2b3a2d3fbb259ac3a, 150027 Bytes. 72 MD unter upload/, Manifest unter validation/ (nicht als Knowledge importieren). Größte Datei 99 Zeilen bzw. 7968 Zeichen. Jeder Canon genau einmal, keine Änderung von Canon-Text oder Sternchenmarkierungen. Keine neue Rechtskonsolidierung.

| Norm | Datei | Neue Zeile |
|---|---|---:|
| 849 | CIC_B04_0849-0863_Taufe.md | 15 |
| 861 | CIC_B04_0849-0863_Taufe.md | 83 |
| 983 | CIC_B04_0972-0986_Sakrament_der_Busse.md | 67 |
| 984 | CIC_B04_0972-0986_Sakrament_der_Busse.md | 73 |
| 1386 | CIC_B06_1385-1389_Straftaten_gegen_Sakramente.md | 27 |

## Tatsächlich ausgeführte lokale Tests

- Python-Syntaxprüfung PASS.
- Generator: Quell- und Ziel-ZIP-CRC, Sequenzen und Quellenzuordnungen gegen Eingabemanifest, vollständige Rekonstruktion der beiden Ursprungs-MD einschließlich originaler Layoutzeichen (SHA-256), 72/72 Fenstergrenzen PASS.
- Separater Vergleich aller 509 Canon-Blöcke einschließlich Sternchenmarkierungen PASS; keine Dubletten.
- Manipulierter Canon in Buch IV/VI jeweils erkannt; Überschreibschutz bei bestehendem Ausgabe-ZIP PASS.
- Erneuter Generatorlauf: alle ZIP-Einträge inhaltlich identisch; ZIP-Zeitmetadaten können differieren.
- Repository-Blob identisch mit tatsächlich ausgeführtem Skript.

Keine unabhängige rechtliche Prüfung aller Normen, keine Zielsysteminstallation, kein Live-Test des neuen Bestands.

## Installation/Nachtest

Nur die bisherigen Dateien CIC_Buch_04.md und CIC_Buch_06.md aus dem aktiven Modell-Wissensbestand entfernen (Originale sichern, nicht global löschen). Alle 72 neuen MD-Dateien aus upload/ importieren und Indexierung abschließen. Übrige fünf CIC-Bücher sowie andere Bestände, Katalog, Skills, Modell, Core und Valves unverändert. Keine doppelte aktive IV-/VI-Fassung. Zugelassener Datenfluss muss vor Verarbeitung bestehen.

R02 und R03 mit unveränderten ursprünglichen Prompts in neuen Chats, maximal drei fachliche Antwortschritte, A0 separat bewerten. Dokumentenauswahl, Textlieferung, Normzuordnung, Quellenstatus, Toolfehler und Laufzeiten vergleichen. Keine Dateinamen oder Canon-Nummern in der Erstantwort-Anweisung vorgeben. Rückfall: 72 Dateien aus aktivem Bestand entfernen und die zwei unveränderten v1.4-Originale wieder zuweisen.

Risiken: höhere Dateizahl und Metadatenmenge; list_knowledge paginiert bei explizitem knowledge_id standardmäßig mit count=50 (max. 200), siehe [Upstream](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py#L3009-L3106). Die fachliche Dokumentenauswahl kann weiterhin scheitern, globale Regex-Suche kann weiter timeouten. Kein separater Index im ersten Prototyp, um die Variable auf Dateistruktur zu begrenzen. Installation und Live-Nachweis NOT_RUN. Keine Produktivfreigabe.
