# AP8.2 – CIC-Textsuche: Timeout-Diagnose und Minimaländerung

Stand 30.11.2026. PO-GO nach D-CIC-02. Ausgangscommit c6f7c4cf2e3a11fcca028cba2744ada77b2b5516. Ergänzung zur bisherigen CIC-Erprobung, keine rückwirkende Änderung historischer Bewertungen.

## Evidenz
- Nachtest v0.5.2: R02 FAIL/FAIL/PARTIAL, R03 FAIL/FAIL/FAIL. Lokale Abrufe häufiger, fachliche Ergebnisse unverändert. Kumulierte Pipezeiten R02 51,4 s, R03 94,7 s. PO-Traces, keine unabhängige Live-Ausführung durch SE.
- grep-Fehler R02/A1 2561,9 ms, R03/A1 2607,1 ms, R03/A2 2572,1 ms; jeweils tool_error, 51 Zeichen.
- PO bestätigte Container openwebui, Image ghcr.io/open-webui/open-webui:v0.11.4. Serverlogs am 30.11.2026 um 14:12:04, 17:40:09, 17:44:07, 17:45:47: MatchBudgetExceeded: Search exceeded 2s, narrow the pattern. Zeitangaben wie im Log; keine Call-ID-Korrelation.
- SE las Core und Upstream-Code v0.11.4: [knowledge_fs.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/knowledge_fs.py#L34-L128), [builtin.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py#L2629-L2747). Regex-Matching-Budget 2 s; literal matching ohne dieses Budget; optionaler file_id-Scope. Core führt Callable aus, ohne eigenes grep-Timeout an dieser Stelle. Konkrete historische Suchargumente fehlen.
- D-CIC-02: explizite Anweisung wörtliches Muster Can. 1386 ohne Regex und Datei-ID. PO-Trace 1 grep, 72 Rückgabezeichen, 715,7 ms, 2 Modellaufrufe, 3014,6 ms insgesamt, COMPLETED. Antwort CIC_Buch_06.md:1478: ### Can. 1386. Technischer PASS; tatsächliche Argumente/Rohpayload nicht im Trace, kein autonomer fachlicher Abnahmelauf, keine Originallektüre beansprucht.

## Änderung
Commit 621f4b215ed31e82f048526a3a9e5855e242efb0, Skill-Blob 48821a8f74df4518d2cd91ac5df053700c4cca18. Genau ein Absatz (Verfahren Punkt 2) ersetzt: kurze wörtliche Suchmuster bevorzugen, Regex vermeiden wenn nicht nötig, bei Fehler/vielen Treffern auf Datei-ID eingrenzen, vorhandene Suchalternative und Fundstellendifferenzierung beibehalten. Kein konkreter Test-Canon im Skill. Statische Prüfungen 6/6 PASS, vollständiger GitHub-Inhaltsvergleich PASS, Diff 1 Zeile hinzugefügt/1 entfernt, ausschließlich Skill-Datei. Core, Systemprompt v0.5.2, Fachbibliothek, übrige Skills und Baseline unverändert.

## Nachtest
PO ersetzt nur den vorhandenen Quellenprüfungsskill, ID unverändert. R03 mit unverändertem Originalprompt im neuen Chat, maximal drei fachliche Antwortschritte, A0 separat bewerten. Prüfen: Suchaktivierung, grep-Fehler, Zielpassagen, fachliche Richtigkeit (insb. can. 983/984 und 1386), Laufzeit. Technische Diagnose nicht mit fachlichem PASS verwechseln. Keine weiteren Änderungen ohne Befund. Rollback: Skill aus c6f7c4cf2e3a11fcca028cba2744ada77b2b5516. Installation und Live-Nachtest NOT_RUN. Keine Produktivfreigabe. Timeout-Ursache bestätigt; autonome Rechercheaktivierung und fachliche Wirksamkeit der Änderung offen.
