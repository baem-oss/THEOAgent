# THEOAgent – Arbeitsprogramm AP9 bis AP12

Stand: 01.12.2026. PO: „einverstanden“ unmittelbar nach SE-Vorschlag, AP8.4 zurückzustellen und die nächste Phase als AP9 bis AP12 zur DRS:KI-Integration zu definieren. Als Zustimmung zum Arbeitsprogramm und zur Vorbereitung AP9 verstanden; keine pauschale Installations-, Rechte-, Release- oder Produktivfreigabe.

## Ausgangslage

- Entwicklungsbranch dev-v2-core-0.4.5, Referenz 751e27e0e9a55f5297b6a32028ee12c9843e2501; Core v0.4.6 eingefroren, Systemprompt v0.5.2, Gemma gesetzt, Requirements v2.1.0 freigegeben im Entwicklungsbranch. AP8.1 bearbeitet, AP8.2 Optimierungsreihe beendet ohne fachliche Abnahme, AP8.3 Handreichung v1.0.1 freigegeben.
- AP8.4 (optional Core v0.4.7: automatischer Retry und Leerzeilentoleranz) zurückgestellt, keine Implementierung. G-03 ebenfalls zurückgestellt, nicht erledigt. SP-01/SP-05/DAT-01 und alle übrigen Requirements unverändert. Keine Übermittlung ungeklärter geschützter Texte oder personenbezogener Eingaben. Nur zulässige, freigegebene synthetische Daten und öffentliche amtliche Quellen in zulässigem Datenfluss; vor Live-Tests konkrete Zulässigkeit sicherstellen.
- AP7 nicht bestanden, keine neue formale Abnahmeserie; Testorakel vor Wiederverwendung fachlich verifizieren. N-04 und Schutzvalidierung offen.
- Historische DRS:KI DEV-Referenz: [Teststand 18.11.2026](TESTSTAND_KNOWLEDGE_WEBSUCHE_SOURCEGUARD_2026-11-18.md), SourceGuard 0.2.3/Systemprompt 0.3.11, keine gleichwertige Integration des neuen Core nachgewiesen. Branch drs-ki-test HEAD zum Zeitpunkt der Planung: 5d9ec669b9d3dcaadd9a58ceb57864b5b4546087. [Alter Zielsystemplan](../testing/DRS_KI_TARGET_SYSTEM_TEST_PLAN.md) als methodische Referenz, nicht als aktuelle Requirements-Baseline. [Zielarchitektur](../architecture/AP2_4_TARGET_ARCHITECTURE.md) und [Core-Freeze](../architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md) beachten.

## Arbeitspakete und Entscheidungspunkte

| AP | Ziel / Ergebnis | Abgrenzung / Abschlusskriterium |
|---|---|---|
| AP9 – Technische Machbarkeitsprüfung | Aktueller DRS:KI-DEV-Iststand, Benutzerrechte, vorhandene Plattformfunktionen, Integrationsmöglichkeiten für eingefrorenen Core und Fachkonfiguration; priorisierte Lücken und kleinster Integrationsweg. | Zunächst reine Bestandsaufnahme, vorhandene Nachweise wiederverwenden. Fehlende Adminrechte respektieren. Abschluss mit begründeter Machbarkeit bzw. konkreten Blockern und PO-Entscheidung über AP10. Keine Installation oder Codeänderung. |
| AP10 – Integration und Zielsystemtests | Nach gesonderter Freigabe und Betreiberberechtigung Integration des freigegebenen Entwicklungsstands in DEV; risikoorientierte technische Funktions-/Schutztests, N-04 sowie relevante T-01 bis T-08. | Abweichungen zur Zielarchitektur offenlegen, keine stillschweigende Absenkung. Keine Produktivinstallation. Lokale 82/82 Offline-Tests ersetzen keinen Zielsystemnachweis. Abschluss: dokumentierter DEV-Stand und Ergebnisse, offene Blocker. |
| AP11 – Fachliche Erprobung | Nach PO- und Betreiberfreigabe begrenzte Erprobung mit ausgewählten qualifizierten Fachanwendern, Handreichung v1.0.1, fachlicher Nutzen und Risiken, zulässige Daten. | Keine formale Abnahme aus Pilotfeedback ableiten; keine reale sensible Fallbearbeitung ohne geklärte Zulässigkeit. Abschluss: nachvollziehbare Erkenntnisse und Entscheidung über Einsatzumfang. |
| AP12 – Abnahme- und Releasevorbereitung | PO-Zielentscheidung, fixierter Korpus, belegte Orakel, gültiges Abnahmeprofil, fachliche/technische und Schutzabnahme, Releasepaket und offene Gates. | Keine neue Schwelle erfinden. G-03 muss für vorgesehenen Einsatz geklärt sein; produktive Bereitstellung und Merge nach main nur gesondert durch PO/Betreiber freigegeben. Bei nicht erfüllter Baseline keine Freigabe behaupten. |

AP9 ist nächste Priorität; AP10–12 sind geplant, konkrete Ausführung und Freigaben folgen nach jeweiligen Voraussetzungen. Keine parallele neue Optimierungsreihe. Neue tatsächliche DRS:KI-Zielsystembefunde ausschließlich auf drs-ki-test dokumentieren; Entwicklungsplanung auf dev-v2-core-0.4.5. Keine Zusammenführung ohne PO-Freigabe.

## AP9 – erster Schritt

Benutzerperspektiven-Bestandsaufnahme im aktuellen DRS:KI DEV: vorhandenes THEOAgent-Profil, sichtbares Modell und Plattformversion, sichtbare Konfigurations- und Bearbeitungsrechte für Modellprofil/Skills/Knowledge/Tools/Functions/Pipes, vorhandene SourceGuard-Version (soweit sichtbar), Werkzeuge und Webpfad. Screenshots oder sichtbare Einstellungen ohne vertrauliche Daten/Geheimnisse. Unzugängliche Angaben als nicht einsehbar markieren. Keine Modellaufrufe und keine Konfigurationsänderung für diesen Schritt. Historischer Stand ist Referenz, nicht aktueller Istnachweis. Erst danach kleinsten erforderlichen Betreiberauftrag und gezielte technische Prüfung festlegen.

SE hat keinen direkten Zugriff auf die laufende DRS:KI-Instanz; aktuelle Rechte, Versionen und Installationsmöglichkeit nicht verifiziert. AP9 noch nicht abgeschlossen. Keine Produktfreigabe.
