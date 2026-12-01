# QE-Prüfauftrag – AP8.2 Abschlussbilanz und Grenzen der Quellenarbeit

**Datum:** 01.12.2026 · **Auftraggeber:** PO · **Gutachter:** unabhängiger QE.

## 1. Dokumentierte PO-Entscheidung

PO im SE-Dialog: „ok, dokumentieren und prüfauftrag an qe“, unmittelbar nach Vorlage der Abschlussbilanz und SE-Empfehlung. Als Zustimmung zur Beendigung dieser Optimierungsreihe, vorläufigen Beibehaltung der Sammlungsbeschreibung, Beibehaltung des Core-Freeze und unabhängigen Überprüfung verstanden. Keine fachliche Produktabnahme, keine endgültige Freigabe der Architektur, keine Freigabe weiterer Entwicklung oder AP8.4. Keine Änderung der Requirements, keine Produktivsetzung, kein Merge nach main.

Der SE empfiehlt: keine Freigabe von search_knowledge_files zum jetzigen Zeitpunkt; keine weiteren kleinteiligen Prompt-, Skill- oder Korpusoptimierungen ohne neue belastbare Evidenz. Der QE soll diese Empfehlung ergebnisoffen prüfen. Gemma bleibt gesetzt; kein Modellwechsel. G-03 (Rechte/Datenfluss) offen. AP8.3-Handreichung bereits PO-abgenommen; erneute Prüfung nur auf sachlichen Änderungsbedarf, keine stillschweigende Änderung.

## 2. Prüfgrundlage und SSOT

Repository https://github.com/baem-oss/THEOAgent, Branch dev-v2-core-0.4.5. Referenzcommit vor diesem Auftrag: 496ca402fc11940e476164fffe75d15f245b89d4. GitHub ist technische Single Source of Truth. Tatsächlichen HEAD und Diff eigenständig prüfen; SHA dient Reproduzierbarkeit, keine alternative SSOT.

Primäre Arbeitsgrundlage:
- [Abschlussbericht Sammlungsbeschreibung](../testing/AP8_2_SAMMLUNGSBESCHREIBUNG_ABSCHLUSS_2026-12-01.md), Commit 496ca40.
- [Vorheriges QE-Gutachten Quellennavigation](2026-12-01-QE-GUTACHTEN_QUELLENNAVIGATION.md) und [SE-Disposition, T1/T2 und PO-GO](2026-12-01-QE-DISPOSITION_QUELLENNAVIGATION.md).
- [AP8.2 QE-Gutachten vom 30.11.](2026-11-30-AP8_2-QE-GUTACHTEN.md), [Disposition](2026-12-01-AP8_2-QE-DISPOSITION.md), [CIC-Live-Bilanz](../testing/AP8_2_CIC_INDEX_LIVEBILANZ_2026-11-30.md).
- [L03 PDF-Nachtest](../../tests/runs/AP8_2/L03_NACHTEST_2026-12-01.md), [Dezember-Prototyp](../testing/AP8_2_DIREKTORIUM_DEZEMBER_PROTOTYP_2026-12-01.md), [vorheriger QE-Auftrag mit L03-MD-Vergleich und D-DIR-01 bis 04](2026-12-01-QE-REVIEWAUFTRAG_QUELLENNAVIGATION.md).
- [Requirements-Baseline](../requirements/BASELINE.md), [Acceptance Profile](../requirements/ACCEPTANCE_PROFILE.md), [PO-Freigabe v2.1.0](../requirements/PO_APPROVAL_V2.1.0.md), [Core-Freeze](../architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md), [AP8.3-Abnahme](../user-guide/AP8_3_PO_ABNAHME_2026-12-01.md), [Fachanwender-Handreichung](../user-guide/THEOAgent_Fachanwender_Handreichung_v1.0.0.md).
- Bei Bedarf: Core, Systemprompt v0.5.2, Skills und OpenWebUI v0.11.4. Keine erneute breite technische Revision ohne konkreten Erkenntnisbedarf.

## 3. Zu überprüfende Abschlussbilanz

Alle Live-Angaben stammen aus PO-gelieferten Antworten und Traces, im Abschlussbericht zusammengefasst. Keine eigenen SE-Live-Aufrufe, keine Rohpayloads der Werkzeuge; Modellwiedergaben nicht mit unabhängigen Originaltexten gleichsetzen. Änderung der Sammlungsbeschreibung plausibel aus 5171 -> 5510 Zeichen, nicht unabhängig an laufender Instanz verifiziert. Konfiguration sonst nach beabsichtigtem Testdesign unverändert.

- T1 vollständige Bestandsliste technisch PASS, 108 Dateien, count=200 explizit angefordert; vorheriges model_unavailable nicht reproduziert.
- Kalender T2 alt FAIL (0/4 Lesungen), T2-B neu PASS (4/4 laut begrenztem Orakel), T2-C neu FAIL (0/4; Eintrag 6. Dezember fälschlich auf 13. Dezember bezogen). Ein erfolgreicher isolierter Lauf, keine Reproduktion und keine kausale Wirkung nachgewiesen.
- Vier CIC-Fälle mit neuer Beschreibung: R01 S1 PARTIAL, R02/R03/R04-NEU S1 FAIL; in keinem S1 lokaler Dokumentabruf. Am Ende alle vier deskriptiv PARTIAL, kein nachgewiesener vollständiger PASS@3. R02 zwei rein technische INCOMPLETE-Versuche in S2; keine vierte fachliche Antwort. R01-Folgeprompts abweichend, Vergleich eingeschränkt. R04-NEU ohne alte Vergleichsbasis.
- Insgesamt 39 Modellaufrufe und 41 ausgeführte Tools in den vier CIC-Fällen einschließlich technischer Wiederholung; 8 Toolfehler, zusätzlich 1 abgewiesener Aufruf. Summe Pipezeiten 286036.9 ms. Kontrollrechnung ausdrücklich Bestandteil des Reviews.
- Wiederholte Textsuchfehler mit 51 Zeichen und ca. 2.5 s passen zur bekannten Timeout-Signatur; tatsächliche Suchmuster nicht belegt.
- Befunde legen nahe, Rechercheaktivierung, Dokument-/Abschnittsauswahl, Verarbeitung und fachliche Auslegung getrennt zu behandeln. Paginierung als primäre Ursache nicht bestätigt. Kein Schluss auf generelle Unbrauchbarkeit von PDF/MD, RAG, Skills oder Gemma aus dieser Stichprobe.

## 4. Prüfaufträge

1. **Evidenz und Rechenprüfung:** Ergebnisse, Kennzahlen, Summen, Testdesign, Vergleichsgruppen und Einstufungen des Abschlussberichts prüfen. Technisches COMPLETED, Quellenstatus, fachlichen PARTIAL, formale Abnahme und Produktfreigabe strikt trennen. Prüfen, ob R02-Technikwiederholung mit Baseline vereinbar und R01/R04-Vergleiche korrekt begrenzt sind. Soweit Rohantworten für Prüfung nötig, diese beim PO anfordern; keine fehlenden Daten rekonstruieren.
2. **Fachliche Stichprobe und Quellenkritik:** Prüfen, ob die Orakel und Einstufungen der vier CIC-Fälle sowie Kalenderreferenzen tragen, insbesondere Cann. 766/767, 849/850/861, 983/984/1386, 1055/1086/1124–1129 und RS 64–66/74. Nur tatsächlich gelesene amtliche Quellen als verifiziert ausweisen, Fundstellen und Fassungsstand angeben; keine Behauptung, Modell-Rohpayloads seien geprüft. Frühere SE-Aussagen über erneute amtliche Quellenprüfungen ohne nachvollziehbaren Abrufnachweis sind nicht als bestätigt zu übernehmen. Fachliche Belegprüfung, sofern nötig, durch qualifizierte Personen ergänzen; keine formaljuristische Freigabe durch QE.
3. **Architekturfolgerungen:** Prüfen, ob die Abkehr von Paginierung als Hauptursache begründet ist und ob die vorhandene Werkzeugarchitektur als hinreichend betrachtet werden darf. Relevanz der Nichtaktivierung, falscher Datei-/Abschnittsauswahl, Kontextumfang, fehlerhafter Tool-Aufrufe und fachlicher Synthese getrennt würdigen. Keine Kausalität aus einzelnen Vergleichsläufen ableiten.
4. **Verhältnismäßigkeit und Freeze:** Ist die Beendigung der Optimierungsreihe technisch vertretbar? Besteht ein konkreter, bislang unberücksichtigter, risikoarmer Ansatz mit nachweisbarem Mehrwert, oder ist weitere Optimierung derzeit unwirtschaftlich? Keine neue Function, zusätzliche Agenten oder breite Testkampagne ohne begründeten Bedarf. Bei etwaigem Vorschlag für weitere Entwicklung genaue Änderung, Nutzen, Risiko, kleinsten aussagekräftigen Test und PO-Entscheidungsbedarf benennen; nicht implementieren.
5. **Konsequenzen für Einsatz und Handreichung:** Prüfen, ob die abgenommene AP8.3-Handreichung die beobachteten Grenzen ausreichend vermittelt: Abrufnachweis ist keine fachliche Prüfung, Normen und Fundstellen unabhängig kontrollieren, keine rechtsverbindliche Nutzung ohne fachliche Prüfung, keine automatische Fortsetzung nach Budgetende. Falls Änderungsbedarf, konkrete Textstelle und minimale Korrektur benennen. DRS:KI-Integration und G-03 offen, keine unbewiesene Übertragbarkeit oder grundsätzliche Ausschlussbehauptung.
6. **Status und offene Punkte:** Mit Baseline/Acceptance Profile abgleichen, welche Anforderungen nachgewiesen, teilweise gestützt, nicht erfüllt bzw. nicht geprüft sind. Keine neue verbindliche Abnahmeschwelle erfinden. Prüfen, ob Abschluss der Versuchsreihe hinreichend dokumentiert ist und welche wesentlichen Risiken für PO-Entscheidung offen bleiben.

## 5. Erwartetes Gutachten

Kompaktes Markdown-Gutachten mit geprüften Quellen/Commitstand, Kontrollrechnung, Findings (ID, Befund, Beleg, Schwere, Auswirkung, kleinste Maßnahme), Grenzen der Prüfung und eindeutiger Empfehlung an den PO:
- Abschlussbilanz bestätigen, präzisieren oder korrigieren;
- Freeze beibehalten oder gesonderten Änderungsbedarf begründen;
- Sammlungsbeschreibung vorläufig beibehalten oder zurückbauen;
- Handreichung unverändert lassen oder minimalen Änderungsbedarf benennen;
- offene Freigabe- und Abnahmepunkte ausweisen.

Keine Repository-Schreiboperation, keine Baseline-, Merge- oder Freigabehoheit des QE. Keine Live-Tests ohne gesonderte Freigabe und zulässige Datenverarbeitung. Eigene Offline-Tests nur bei sachlichem Bedarf, tatsächlich ausführen und als solche kennzeichnen. Gutachten an PO, unveränderte Archivierung durch SE nach Auftrag. Unabhängige fachliche Quellenprüfung nicht durch technische Testergebnisse ersetzen.
