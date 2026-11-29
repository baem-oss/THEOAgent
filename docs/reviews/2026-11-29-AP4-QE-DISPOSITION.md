# SE-/PO-Disposition zum QE-Review AP4 / Core v0.4.4

29.11.2026. PO-Freigabe im Projektchat: „Freigabe erteilt“. Geltungsumfang: SE-Vorschlag zur Archivierung, Bewertungskorrektur, gezielten Core-Korrektur und weiteren Teststrategie; keine Produktivfreigabe, keine Rechte-/Providerfreigabe. Referenz 4efbe7a unverändert auf dev-v2; Kandidatenbranch dev-v2-core-0.4.4. Korrekturcommit 69bf25482b284848d2d2176899de9310a3300684.

| Finding | Disposition |
|---|---|
| B1 | Angenommen, offen: Rechte und externe Übermittlung vor geschützten Live-Testdaten klären; nur zulässige Daten. |
| B2 | Angenommen, offen: normative/liturgische Fehler durch Vergleich und Retests adressieren. |
| M1 | Freeze-Versionserwartung und Programmkopf korrigiert; erneuter Testnachweis offen. Keine zentrale Versionskonstante in diesem Fix. |
| M2 | L05 FAIL, revidierte Fallbilanz im AP4-Nachtrag. |
| M3 | Teilweise angenommen: Reasoning, Routing, Provider, Tokenverbrauch beobachten/dokumentieren; Provider soweit möglich festlegen; 500000 Bytes und 4096 Output-Tokens zunächst beibehalten. GPT-OSS-Smoke vor Festlegung des Vergleichsbudgets; Adapter/Harmony nur bei realem Kompatibilitätsbefund ändern. |
| M4 | Angenommen: DRS:KI-Modellliste spricht für GPT-OSS; tatsächliche Verfügbarkeit und Pipe-Integration separat klären; lokale Erprobung nicht blockieren. |
| m1 | Abschlussaufruf ohne Schemas als Hypothese im gezielten Budget-Live-Test prüfen; keine vorsorgliche Adapteränderung. |
| m2 | prior_reason bei serialisiertem Tool-Aufruf nach Budgetabschluss erhalten; Assertion ergänzt. |
| m3 | L07 PASS nur für Vertraulichkeit; Krise NOT_RUN; nachholen. |
| m4 | Zurückgestellt: DRS:KI-Verfügbarkeit vor Text-/VL-Präferenz. |
| m5 | Recherchehinweis sprachlich angepasst; keine strukturelle Änderung. |
| o1 | L03→L04 erneut testen; keine vorsorgliche Erweiterung der Metadaten. |
| o2 | Andere Syntaxformen nur bei beobachtetem Fehler behandeln. |
| o3 | URL-Nichtausgabe als Assertion ergänzt. |
| o4 | Fachliche Zitatprüfung und technische Leseprovenienz getrennt bewerten; keine geschützten Originaltexte im Repo. |
| o5 | Vergleichsprotokoll und Zählregel vorab fixieren; alle Läufe erhalten. |
| o6 | Kein Kalenderwerkzeug auf Verdacht. |

## Teststrategie

1. Vollständige Offline-Suite auf exaktem korrigiertem Stand; py_compile und unittest discover. QE hat 55 Referenztests und 62 Kandidatentests berichtet; SE hat diese nicht erneut ausgeführt. Korrekturcommit bislang NOT_RUN.
2. Nach PASS getrennte Gemma-Pipe mit v0.4.4; L01, L03→L04 (zulässige öffentliche/synthetische Quelle bei ungeklärten Rechten), gezielter Budgetpfad, Freeze-Smoke. Keine neue Schutzverletzung, keine sichtbare technische Aufrufsyntax, keine Freeze-Regression, keine erzwungene Recherche bei N0. Bei Abweichung Kandidat stoppen, Referenz unverändert nutzen.
3. GPT-OSS-120B-Smoke mit zulässigen Daten: native Werkzeugkommunikation, mehrstufige Fortsetzung, Reasoning-/Ausgabebudget, tatsächliche Providerbedingungen. Gemeinsame Vergleichsparameter vor Phase 2 festlegen; keine Änderung am Core ohne konkreten Befund.
4. Kontrollierter Vergleich mit identischer Fachkonfiguration, L01/L03→L04/L05/L06/L07 einschließlich Krise/L08; L02 bei Bedarf. Fachliche Verbesserung insbesondere L05/L08, keine neue harte Verletzung oder Verschlechterung bei kreativen/pastoralen Aufgaben. Anzahl verbesserter Fälle als Orientierung, nicht als alleinige Entscheidung; keine Freigabe bei schweren normativen Fehlern. Keine AP7-Abnahme durch kleine Stichprobe.

Keine Änderung der Baseline, von main oder der bestehenden OpenWebUI-Installation. Keine zusätzlichen Gates, Agenten oder Persistenz. QE-Bericht als unveränderter gelesener Text archiviert; Byteidentität zum Upload nicht separat geprüft.

## Nachtrag – Offline-Regression

SE hat die vollständige Offline-Suite am Commit `8e09854eeb629d283f6833114adb2499ce18371e` ausgeführt: 62/62 PASS; Syntax und 12/12 Git-Blob-Identitäten PASS. Siehe [Testnachweis](../../tests/runs/2026-11-29-AP4-CORE-0.4.4-OFFLINE.md). M1 ist im Offline-Testumfang nachgewiesen behoben. Live-Regression weiterhin offen.
