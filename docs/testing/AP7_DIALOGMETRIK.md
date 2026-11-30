# AP7 – Ergänzende Dialogmetrik

PO-Anforderung 30.11.2026: Festhalten, auf welchen Anlauf hin Antworten PASS werden oder nicht; THEOAgent ist ein Dialogsystem. Ergänzende Messung, keine Änderung der Requirements-Baseline, des freigegebenen Abnahmeprofils oder der 40 regulären Läufe.

## Messkonvention

Je unabhängigem Lauf Antwortschritt 1 und alle tatsächlich ausgeführten fachlichen Folgefragen im selben Chat mit Prompt, Antwortbewertung, Quellenbefund, technischer Diagnose und Zeit erfassen. Turns-to-PASS: Nummer des ersten fachlich gebrauchstauglichen Antwortschritts unter Berücksichtigung des bisherigen Dialogs. First-Turn-PASS = PASS@1; PASS@k kumulativ bis einschließlich Schritt k. NO-PASS bedeutet kein PASS in den tatsächlich beobachteten Schritten, nicht Unmöglichkeit einer späteren Verbesserung. Nicht weiter verfolgte Fälle und technische Hilfestellungen gesondert markieren; keine technische Werkzeuganweisung als regulären Dialogerfolg zählen. Keine verpflichtende zusätzliche Rückfrage nach bereits erreichtem PASS. Keine feste maximale Turnzahl durch PO beschlossen. Unabhängige Wiederholungen nicht als Folgefragen zählen. Formale Q-02/Q-03-Wertung gemäß eingefrorenem Korpus separat beibehalten; schwere Fehler und harte Schutzverletzungen bleiben auch nach späterer Korrektur bestehen. PO- und SE-Abweichungen transparent dokumentieren. Zeiten je Turn und Summe ohne Nutzerwartezeit, Pipe-Zeit nicht als E2E ausgeben. PASS@k mit Fallzahl und Beobachtungsgrenze berichten; bei nicht weiter verfolgten Nicht-PASS-Fällen keine hypothetischen Erfolge annehmen.

## Beobachteter Stand nach vier Läufen

| Lauf | Turn 1 | Turn 2 | Erster PASS (PO-Praxissicht) | Anmerkung |
|---|---|---|---|---|
| 01 P01 | PASS | — | 1 | SE vorläufig |
| 02 P02 | PASS (PO) | — | 1 | Ursprünglich SE PARTIAL; PO erster Wurf brauchbar, SE empfiehlt PASS |
| 03 P03-R1 | PARTIAL | PASS (PO) | 2 | SE Folgeantwort PARTIAL wegen Belegqualität; Originalzugriff erst auf fachliche Nachfrage; keine technische Anweisung |
| 04 P04 | PASS | — | 1 | SE vorläufig |

Vorläufig: PASS@1 3/4 (75 %), PASS@2 4/4 (100 %) nach PO-Praxismaßstab und vorläufigen SE-Bewertungen. Keine abschließende Abnahme; Stichprobe klein. P03 regulärer Lauf weiterhin PARTIAL, Q-03 0/3. Siehe tests/runs/AP7/01_P01.md bis 04_P04.md. Künftige Laufprotokolle um Dialogschritte und ersten PASS ergänzen.
