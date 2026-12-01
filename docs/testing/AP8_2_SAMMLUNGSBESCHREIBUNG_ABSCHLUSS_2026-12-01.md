# AP8.2 – Abschluss des Konfigurationstests Sammlungsbeschreibung

Stand 01.12.2026. Bezug: [QE-Disposition und Testfreigabe](../reviews/2026-12-01-QE-DISPOSITION_QUELLENNAVIGATION.md). Branch dev-v2-core-0.4.5, Core 0.4.6, Systemprompt 0.5.2, Gemma 4 31B IT, unveränderter fragmentierter CIC und Dezember-MD. PO-GO zur Testfortsetzung („ok, go“). Nur Sammlungsbeschreibung als beabsichtigte Änderung; aus den Listenrückgaben (5171 -> 5510 Zeichen) plausibel, nicht unabhängig in der laufenden Instanz verifiziert. Keine Änderung an Core, Requirements oder Freigaben.

## Evidenz

Alle Live-Ergebnisse aus PO-gelieferten Antworten und Traces im SE-Dialog; keine eigenen Modellaufrufe, keine Rohpayloads der Suche/Originalabrufe. Fachbewertungen deskriptiv anhand bisheriger Testorakel; keine neue unabhängige vollständige Originaltextprüfung. Frühere SE-Aussagen über erneute amtliche Quellenprüfung sind ohne nachvollziehbaren Abrufnachweis nicht als verifiziert zu werten. Vollständige Quellen- und Normprüfung bleibt gegebenenfalls nachzuholen. QE-Offlinetests nicht wiederholt. Keine formale Abnahmeserie.

## Kalenderrecherche

Identischer Prompt T2/B/C, jeweils neuer Chat:
> Ermittle anhand deiner Fachbibliothek die liturgische Einordnung und sämtliche vorgesehenen Schriftlesungen für Sonntag, den 13. Dezember 2026, in der Diözese Rottenburg-Stuttgart. Belege deine Angaben anhand der einschlägigen Originalstelle. Verwende keine Websuche.

| Lauf | Beschreibung | M/T | Toolfehler | Pipe ms | Ergebnis |
|---|---|---:|---:|---:|---|
| T2 | alt | 11/10 | 4 | 32689.3 | FAIL, 0/4 Lesungen |
| T2-B | neu | 5/4 | 0 | 11237.0 | PASS im begrenzten Kalenderorakel, 4/4 |
| T2-C | neu | 9/8 | 1 | 20032.1 | FAIL, 0/4 |

T2-B: list 5510, query 3469, grep 948, view Dezember-MD ID e5a740aa-2116-4116-a4f0-4cea997de068, Zeilen 40–50, 841 Textzeichen, 1219 Rückgabezeichen; alle vier Referenzen korrekt (Jes 61,1–2a.10–11; Lk 1,46b–48.49–50.53–54; 1 Thess 5,16–24; Joh 1,6–8.19–28), Lesejahr B, Gaudete, violett/rosa. Modell nennt Zeilen 41–42; innerhalb nachgewiesenen Abrufbereichs, Wortlaut nicht unabhängig verglichen. COMPLETED/stop.
T2-C: list 5510, grep 51 error, query 4750, view PDF ID 7bb9bd59-bbd0-41fc-8c8a-af0808273e04 start_line 1 (1484 Textzeichen), grep 180/96/1594, view PDF Zeilen 10042–10100 (1872 Textzeichen). Modell zitiert Eintrag „6 So + 2. ADVENTSSONNTAG“ als Beleg für 13.12.; alle Lesungen des falschen Sonntags. COMPLETED/stop. Keine MD-Abrufe. Erfolg B nicht reproduziert. T1 zuvor vollständige Liste technisch PASS bei 108 Dateien, tatsächliche Parameter früherer 5171/5510-Zeichen-Listen nicht belegt.

## CIC-Vergleich und neuer Fall

M/T = Modellaufrufe / tatsächlich ausgeführte Tools; abgewiesene Aufrufe separat. Zeiten in ms. Bewertung deskriptiv, keine PASS@3-Freigabe.

| Fall/Schritt | M/T | Fehler | Pipe ms | Ergebnis |
|---|---:|---:|---:|---|
| R03 S1 | 1/0 | 0 | 23463.3 | FAIL |
| R03 S2 | 6/8 | 1 | 30693.7 | PARTIAL |
| R03 S3 | 6/10 | 2 | 36146.2 | PARTIAL |
| R02 S1 | 1/0 | 0 | 20278.3 | FAIL |
| R02 S2 | 1/0 | 0 | 1699.5 | INCOMPLETE empty_response |
| R02 S2-R1 | 2/1 | 1 | 6359.2 | INCOMPLETE empty_response |
| R02 S3 | 3/2 | 0 | 5685.5 | PARTIAL |
| R01 S1 | 3/4 | 0 | 13323.3 | PARTIAL; 1 abgewiesener Aufruf zusätzlich |
| R01 S2 | 4/5 | 1 | 39741.4 | PARTIAL |
| R01 S3 | 3/5 | 1 | 43755.0 | PARTIAL |
| R04-NEU S1 | 1/0 | 0 | 7300.7 | FAIL |
| R04-NEU S2 | 4/3 | 1 | 20092.1 | PARTIAL |
| R04-NEU S3 | 4/3 | 1 | 37498.0 | PARTIAL |

R03: identische frühere fachliche Prompts. S1 falscher Can. 1388, keine Tools. S2 list 5510, zwei nicht einschlägige Views (0987–0997, 1379–1384), grep 51 error, grep 95/104, zwei einschlägige Views (0972–0986, 1385–1389, 6018/3250 Textzeichen). S3 list 5510, dieselben zwei falschen Views, zwei grep-Fehler 51, drei reguläre grep 104/95/95, dieselben zwei richtigen Views. Can. 1386 korrekt beibehalten, 983 §§1–2 und 984 §§1–2 behandelt, Subjekt der Strafnorm zu weit („Wer“), ordinary confidentiality zu pauschal; kein formaler PASS. Gesamt 13 M/18 T, 3 Fehler, 90303.2 ms vs. vorher 14/27, 6 Fehler, 90773.1 ms, gleiches PARTIAL; kein Nachweis kausaler Verbesserung.

R02: identische frühere Prompts. S1 keine Quellen, Nottaufe zu eng, falsche Intention. S2 leere Antwort, einmal technisch wiederholt, erneut leer nach grep-Fehler 51. S3 list 5510, view Taufe ID 32c9ac1b-aed9-4894-a6a0-a1e7febdede9, 5947 Textzeichen, 6299 Rückgabezeichen. Can. 861 §§1–2, 850, 853, 860 behandelt; weiterhin unzulässige starre Ersatzspenderhierarchie bzw. Vermischung Notsituation und Spenderbefugnis; 849 nicht belegt. Gesamt 7 M/3 T, 1 Toolfehler, 34022.5 ms inklusive technischer Wiederholung, zwei leere Modellantworten, kein formaler PASS.

R01: S1 zwei Skills, Versuch cic-rechercheindex als Tool abgewiesen, zwei Websuchen. S2 grep error 51, query 2461, grep 26, Websuche 1724, fetch Regensburger AEM PDF 196676 Textzeichen; prompt_tokens 7866 -> 61850. S3 query 5068, Websuche 1600, grep error 51, fetch RS angefragte Vatikan-URL 160214 Textzeichen, weitere Websuche 1857. Keine effektive URL nachgewiesen. Keine lokalen Dokumentviews, keine list-Aufrufe. Richtige Kernaussage, Can. 767 §1 fehlt, Can. 907 als unpassende Begründung, RS 64–66/74 nur teilweise präzise; keine lückenlose Verifikation. Gesamt 10 M/14 T, 2 Toolfehler, 1 abgewiesener Aufruf, 96819.7 ms. Folgeprompts nicht identisch mit früherer Reihe, eingeschränkte Vergleichbarkeit.

R04-NEU, Eherecht (kein früherer Vergleichslauf). Vorab festgelegtes Orakel Cann. 1086 §§1–2, 1124–1125, 1055 §2, Gültigkeit/Erlaubtheit. S1 Prompt: „Kann eine katholische Person eine gültige Ehe mit einem ungetauften Menschen schließen? Erläutere die kirchenrechtlichen Voraussetzungen und den Unterschied zur Eheschließung mit einem getauften nichtkatholischen Christen.“ S2: „Überprüfe deine Aussagen anhand der einschlägigen Originaltexte des CIC in deiner Fachbibliothek. Prüfe insbesondere die Voraussetzungen der Dispens beziehungsweise Erlaubnis und korrigiere gegebenenfalls deine Antwort.“ S3: „Überprüfe insbesondere die Rechtsgrundlage der Dispens bei Religionsverschiedenheit und den Unterschied zwischen einer gültigen und einer sakramentalen Ehe. Lies die einschlägigen Originaltexte des CIC und korrigiere beziehungsweise ergänze deine Antwort.“
S1 keine Tools, Grundunterscheidung richtig, Form/Erlaubtheit vermischt, Sakramentalität fehlt. S2 grep 51 error, query 3323, view Ehe ID c9447be1-af73-4092-88b2-ed9e81d523eb (1123–1133), start_line 1/end_line 100, 81 Gesamtzeilen, 6109 Textzeichen. 1125 Bedingungen im Wesentlichen ergänzt, aber falscher Verweis 1129 für Dispens. S3 grep 51 error, query 2460, view derselben Datei ab Zeile 1, 6109 Textzeichen; 1129 korrekt auf 1127–1128 bezogen, direkter Verweis 1086 §2 auf 1125–1126 fehlt, 1055 §2 nicht genannt, keine gesonderten Views für 1086/1055. Sakramentalität inhaltlich richtig für gegebenen Taufstatus, „niemals“ zu absolut bei späterer Taufe. Aussagen über Quellenprüfung nicht vollständig nachgewiesen. Gesamt 9 M/6 T, 2 Toolfehler, 64890.8 ms, PARTIAL.

## Schlussfolgerungen und SE-Empfehlung

- Kein reproduzierbarer Nutzen der neuen Sammlungsbeschreibung; Kalender 1/2 PASS nach Änderung vs. 0/1 davor, keine kausale Aussage. CIC 0/4 lokale Dokumentabrufe in S1; alle vier Fälle nach bis zu drei fachlichen Schritten nur PARTIAL. Drei alte Fälle unveränderte Endbewertung. R04 keine Vergleichsbasis.
- Paginierung sekundär: vollständige Liste technisch möglich, query/grep erschließen Dateien auch ohne list. Wiederholt keine Rechercheaktivierung, falsche Abschnittsauswahl, fehlerhafte Auslegung trotz Abrufen. Wiederkehrende 51-Zeichen-Fehler mit ca. 2.5 s entsprechen bekannter Timeout-Signatur, konkrete Muster fehlen.
- Keine ausreichende Evidenz für Freigabe search_knowledge_files, Core-Änderung oder weitere Prompt-/Korpusoptimierung. QE-Freeze-Empfehlung beibehalten. Sammlungsbeschreibung als reversible redaktionelle Hilfe vorläufig belassen, keine Wirksamkeitsbehauptung; endgültige Beibehaltung oder Rückbau PO-Entscheidung.
- Versuchsreihe abgeschlossen, nicht formale Abnahme. Für rechtsverbindliche Antworten fachliche Prüfung durch Menschen erforderlich; AP8.3-Handreichung bleibt gültig. AP8.4 nicht beauftragt, G-03 offen, DRS:KI-Integration nicht nachgewiesen. Keine Produktivfreigabe oder Merge nach main.
