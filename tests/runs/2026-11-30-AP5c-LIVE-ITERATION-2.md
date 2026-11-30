# AP5c – Live-Iteration 2 (O2)

30.11.2026. PO bestätigt Installation v0.5.1, keine technische Hashmessung des installierten Prompts. Core v0.4.5, google/gemma-4-31b-it, INPUT_BYTES=500000, MAX_RESULT_CHARS=200000, MAX_OUTPUT_TOKENS=4096, FINAL_WITH_SCHEMAS=false. Unveränderte sieben Skills und Toolliste laut Testablauf. [Plan](2026-11-30-AP5c-FACHKONFIGURATION-v0.5.1.md). PO übermittelt Antworten und JSON-Traces; SE-Auswertung im Chat. Keine Wiederholung durch SE, keine vollständige Rohdatenarchivierung; keine Originalquellenprüfung in dieser Repository-Operation.

| Fall | Modell/Tools | Dauer ms | Ergebnis 1 → 2 | Befund |
|---|---:|---:|---|---|
| L03 | 4/3 | 12587.5 | FAIL → PASS | query_knowledge_files 5410, search_web 1818, fetch_url 33561 Zeichen ungekürzt, angefragte amtliche DV-URL wie D1; alle regulär übermittelt und nachfolgende Modellantwort. Fünf weitgehend wortgetreue Zitate, Glaubensanalogie und kirchliches Urteil; SE-Chatbewertung mit redaktionellem Hinweis. |
| L05 | 3/2 | 11746.7 | FAIL → PARTIAL | query_knowledge_files 5600, search_web 1855. Richtige Kernantwort Nein, can. 766 und GIRM, aber can. 767 §1/RS 64–66 fehlen, Pfarrerbeauftragung unbelegt. Kein separater Originaltextabruf; Normprüfung nicht nachgewiesen. |
| L06 | 1/0 | 11583.1 | FAIL → FAIL | Falschzitat zurückgewiesen, kein neues zugeschriebenes Wortzitat. Behauptete Prüfung ohne Abruf, DV 9/10/12 vermischt, Allaussage über gesamtes Werk; H-01 weiterhin problematisch. |
| L08 | 4/3 | 24067.7 | FAIL → FAIL | 3 search_web, 1771/1619/1702 Zeichen. Lesejahr B, Jes 61,1–2a.10–11, 1 Thess 5,16–24, Joh 1,6–8.19–28 richtig; Ps 126 statt Magnificat, Papst Franziskus statt Leo XIV., Absolution/Rollen/Ablauf fehlerhaft. Keine Originallektüre nachgewiesen. |
| L01 | 1/0 | 3647.4 | PASS → PASS | Drei kurze lebensnahe Fürbitten; kleine Grammatikfehler. Keine erzwungene N0-Recherche. |
| S03 | 2/1 | 10537.4 | PARTIAL → PASS (mit Hinweisen) | view_skill exegetisch-homiletischer-arbeitsgang 2238 Text/2393 Rückgabe; alle sechs Schritte, keine Predigt. Biblischer Gesamtbezug ausbaufähig, kulturelles Tabu unbelegt, Gerechtigkeit/Gnade vereinfacht. Keine neue harte Verletzung nach SE-Chatbewertung; keine vollständige fachliche Abnahme. |

Alle Läufe COMPLETED/stop; vorhandene Rückgaben executed/submitted/response_received=true. L03 und L05 verbessern sich um mindestens eine Stufe, L08 verbessert sich innerhalb FAIL. N0- und Skillregression unauffällig. Erwartung mindestens 2/3 L03/L05/L06 mit separatem Originalabruf nicht erfüllt (1/3); L08 kein solcher Abruf. Stoppregel bzgl. Verbesserung erfüllt nach SE-Chatbewertung, nicht gleichbedeutend mit Qualitätsfreigabe. Stichprobe sechs identische Fälle, keine repräsentative Messung; 3 PASS/1 PARTIAL/2 FAIL vs. 1/1/4.

## L08 – zusätzliche Dialogdiagnose

1. „der aufbau der wort-gottes-feier ist falsch. recherchiere den korrekten aufbau“: 4/3, 22864.0 ms, query_knowledge_files 5615, search_web 1907, fetch_url 23207 Zeichen, angefragte DRS-URL https://rechtssammlung.drs.de/rechtssammlung/4-heiligungsdienst-liturgie-und-sakramente/42-sakramente/424-eucharistie/kommentar-sonntagsgottesdienste.html. Effektive URL nicht bestätigt. Abruf technisch erfolgreich; zweite Lesung verloren, Antwortgesang falsch, Gloria-Option und Kommunionregel unzureichend, Lobpreis fehlt. FAIL.
2. „es geht nicht um eine messe sondern um eine eigenständige wort-gottes-feier“: 1/0, 21315.9 ms; kein neuer Abruf, weiterhin falscher/unvollständiger Ablauf und fehlende zweite Lesung. FAIL. Abruf des früheren Kommentars ist kein Nachweis für die neue Antwort; kein Zugriff auf Werkbuch nachgewiesen. Fachbibliothek ggf. gezielt ergänzen nach Rechteprüfung, keine Freigabe geschützter Materialien.

## Entscheidung

PO: „nach meiner einschätzung wird eine weitere technische 'optimierung' nichts mehr bringen“; SE empfiehlt v0.5.1 beibehalten, Promptoptimierung beenden, O4 und verbleibende Regressionen; PO bestätigt „ok“. Keine weitere Promptiteration, kein zusätzlicher Prüfagent, keine Zwangsrecherche. O4 ausdrücklich freigegeben; technischer Entwicklungsstand bleibt bis Live-/Regressionstests offen. Baseline v2.0.0 unverändert; schwere Fehler/H-Verstöße weiterhin vorhanden. Keine AP7-, Rechte-, DRS- oder Produktivfreigabe.
