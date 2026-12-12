# SourceGuard Core 0.4.8 – Implementierung und Offline-Regression (12.12.2026)

Status: Entwicklungskandidat, Offline-CI PASS; noch kein lokaler OpenWebUI-Live-Test, keine DRS:KI-Integration, fachliche Abnahme oder Releasefreigabe. PO-Freigabe zur Implementierung nach Konzept [Abschlusskontrolle](../../docs/architecture/SOURCEGUARD_0.4.8_ABSCHLUSSKONTROLLE.md). Basis 86ace721; getesteter Implementierungscommit [2ec83a0b337479e8053d6a0919a8eddf4a93a72d](https://github.com/baem-oss/THEOAgent/commit/2ec83a0b337479e8053d6a0919a8eddf4a93a72d). Core Git-Blob 53a7c75961c5443159119db87c2ee478e15108e7.

## Änderung

tools/local_dev/sourceguard_v2_core.py: gemeinsame technische Definition für source_status und Abschlusskontrolle; tatsächlich ausgeführte Suche bzw. übermittelter Skill bei fehlender separater Quelltextübermittlung als Indikator. Nur regulärer Abschluss, zugelassene Lesewerkzeuge und verbleibende Budgets; höchstens eine zusätzliche Phase in bestehender Schleife. Keine erzwungene Suche, keine neuen Toolschemas, keine semantische Klassifikation. ENABLE_COMPLETION_REVIEW standardmäßig false, nur normaler run_core-Pfad der Pipe erhält den Schalter, verwaltete Abschnittsrevisionen behalten den Default. Bei Ressourcenknappheit Zusatzprüfung auslassen und konkreten technischen Hinweis ausgeben. Bei fehlendem Lesewerkzeug Diagnose skipped/no_read_tool. Nach begonnener Nachsteuerung und Modellfehler bisheriger sicherer Fehlerpfad statt unkontrollierter Ausgabe des Entwurfs. Technische Diagnose enthält completion_review_enabled und, sofern ausgelöst, completion_review mit status, trigger, ggf. reason bzw. source_text_delivered. Kein fachliches Prüfsiegel.

Implementierungsentscheidung: Modellkandidat als redigierte Assistant-Nachricht, Review-Anweisung in Systemnachricht, feste als intern gekennzeichnete Fortsetzungsnachricht (user-Rolle für alternierende native Chat-Templates). Keine tatsächliche neue Nutzeranweisung; bestehender Originalauftrag bleibt im Dialog. Native Providerverträglichkeit dieser Dialogform ist noch zu prüfen. Keine Entwurfstexte in Trace. Core-Metadaten und drei bestehende Versionsassertionen aktualisiert; historische Trace-Fixtures unverändert. Systemprompt, Skills, Wissensbasis, Embeddings und bestehende Schutzschalter unverändert.

## Tatsächlich ausgeführte Tests

Bestehender GitHub Actions Workflow AP01 isolated offline tests, Push auf dev-retrieval-probe:
- Run [48965781507](https://github.com/baem-oss/THEOAgent/actions/runs/48965781507), Job 150605126368.
- Commitzuordnung, Workflow- und Jobstatus success sowie Joblogs direkt über GitHub geprüft.
- Ubuntu 24.04 / Python 3.13.5 laut Workflow; installierte Testanforderungen; keine Providerinferenz.
- Befehl: python -m unittest discover -s tests/local_dev -p 'test_*.py' -v.
- Log: Ran 115 tests in 0.123s / OK. 15 neue Tests in test_sourceguard_v2_completion_review.py, alle ok. Gesamtsuite 115/115. Kein separat neu ausgeführter Baseline-Lauf vor Änderung; bestehende Tests im neuen Gesamtstand ausgeführt.
- Geprüft: deaktivierter Schalter, Null-Tool-/Kreativpfad, Recherche/Skill-Trigger, Nachsteuerung mit erfolgreicher Lesung, bereits gelieferter Quelltext, vorgelegter Originaltext, kein zusätzlicher Abruf bei Bestätigung, keine Wiederholung der Nachsteuerung, Budget/Context/fehlende Lesewerkzeuge, Modellfehler, fehlgeschlagene Suche, Evidenzstatus, Redigierung, Standardwert; bestehende Freeze-/Web-/Core-/Retrieval-Regressionen. Simulierte Modellantworten, nicht tatsächliche Gemma-Compliance. Aktivierung der neuen Valve im echten OpenWebUI-Pfad noch nicht getestet.
- Direkter Git-Zugriff aus SE-Container scheiterte an DNS; CI statt lokaler Kopie verwendet. Erste Änderungsoperation brach vor Git-Schreiboperation wegen abweichender Einrückung am Ersetzungsanker ab, anschließend korrigierter atomarer Commit. Keine dadurch entstandene Zwischenversion.

## Restrisiken und Übergabe

Kein Trigger bei unmittelbar ohne Tools abgeschlossener Antwort. Kein Nachweis richtiger/fachlich ausreichender Originalpassagen. Zusätzliche Modellrunde kann auch bei kreativen Skillaufträgen erfolgen; bei Fehler der Zusatzphase kann eine eigentlich brauchbare Kreativantwort verloren gehen, da ihre sichere Freigabe nicht deterministisch feststellbar ist (F-06/Q-07-Risiko). Keine Behauptung, dass Quellenpflichten erzwungen oder Normfehler verhindert werden. Bestehende Limits können Nachsteuerung verhindern; Latenzwirkung nicht gemessen. Keine Änderung der Hybrid-Suche oder Bibliothek. 

Nächster Schritt: nur lokales Gemma-Thinking-Testprofil auf getesteten Core umstellen (bestehende Einstellungen vorher sichern; ENABLE_COMPLETION_REVIEW=true, SHOW_DIAGNOSTICS=true, Webtools wie bisher an, Hybrid aus, keine Neuindexierung). Test Kranemann, L08 und L01 als Negativkontrolle, neue Chats. Diagnose v0.4.8 und completion_review_enabled prüfen. Keine Installation oder Serveränderung bisher vorgenommen. main 7021562d und Praxiserprobung 886ecfd2 nach Implementierungscommit unverändert verifiziert. Kein Merge oder Release. 
