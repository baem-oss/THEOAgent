# Lokale DEV-Fachkonfiguration – AP4-Vorbereitung

Stand 29.11.2026. Technisch bereinigte Arbeitskonfiguration, keine fachliche Abnahme. PO bestätigt v0.3.11 als Ausgangsreferenz und beauftragt technische Schulden zu beseitigen. Basis f199251a909cb8443356502d461b7da4a423fc16.

- [Systemprompt v0.4.0](SYSTEMPROMPT_v0.4.0.md), abgeleitet aus [v0.3.11](../../docs/drs-ki/THEOAGENT_DEV_SYSTEMPROMPT_v0.3.11.md) (Blob 2548f17fd3ac93c2df563f8e6b09a3943de97487); PO übermittelte im Chat zusätzlich den Prompttext. Kein maschineller Bytevergleich mit dem installierten Profil.
- [Core v0.4.3](https://github.com/baem-oss/THEOAgent/blob/c2bda8860fecf93b9ba7e90fd49cb5cf77e13f59/tools/local_dev/sourceguard_v2_core.py) bleibt unverändert.
- Sieben Skills aus config/drs-ki/skills übernommen; sechs bytegleich im API-Text, Quellenprüfung gezielt technisch angepasst. Historische Dateien bleiben unverändert.

## Änderungen

Entfernt: alte separate SourceGuard-Toolverträge und Statuscodes, DRS-spezifische Werkzeuglisten und fixe Korpusbehauptung, obligatorischer Skill-Ladeworkaround, alter F-C1-Folgefrage-Workaround, starre Suchreihenfolge und Acht-Aufrufe-Deckel im Quellenprüfungs-Skill. Native Toolauswahl und Ressourcenbudgets liegen beim vorhandenen Core/Modell. Nachweisstufen und optionale Druckseiten entsprechend freigegebener Baseline v2.0.0; keine neuen fachlichen Kriterien. Vertraulichkeit, Krisenregeln, Freeze und Quellenwahrheit erhalten. Menschliche Prüfung bei folgenreichen Aussagen bleibt.

## Installation und Grenzen

Im lokalen THEOAgent-Profil den Systemprompt durch v0.4.0 ersetzen und die sieben lokalen Skillfassungen zuweisen bzw. bestehende sechs unveränderte Skills wiederverwenden. Alte separate SourceGuard-Funktionen nicht zusätzlich zuweisen. Core-Valves native/web nur bei bestätigter Zulässigkeit und passender Betreiberkonfiguration aktivieren. Core v0.4.3 ist ein synthetisches DEV-Profil; keine ungeklärten geschützten Fachtexte oder personenbezogenen Daten übertragen. Klippert-Fälle erst nach konkreter Rechte-/Providerfreigabe; sonst BLOCKED. Dauerhaft sichtbaren Anonymisierungshinweis und Datenfluss vor Modellübermittlung separat prüfen. Die Konfiguration installiert keine Tools und ersetzt keine Rechteprüfung.

Statische Prüfung in der Repository-Operation: sieben Skills vorhanden, sechs unverändert, alte Funktionsnamen im neuen Prompt und Quellenprüfungs-Skill nicht vorhanden, zentrale Schutzregeln im Prompt erhalten, Core-Blob unverändert. Kein neuer Offline-Code-Test, keine lokale Installation, kein Live-Test; AP4-Ausführung offen. AP5 fachliche Festlegung bleibt offen. Keine Baseline-Änderung und kein Merge nach main.

## Herkunft der Skills (Git-Blobs am Ausgangscommit)

- exegese-homiletischer-arbeitsgang: 0bd4beee7359823986b7acac898c7a7e7349dd4e
- homiletik: 79d386a460f535dd4083eef9b0fef1f3abc870e0
- liturgische-texte: dbc31ca8bbe7947421bac201af9c8ea56d683446
- pastorale-sensibilitaet: d647f0a94dbe98c9f0ba95e5745c83335f677284
- qualitaetskontrolle: e806a626807b57d80c081d3b1f0910204ee5a22c
- theologische-grundlagen: 12ee540127f5fc869f6a6b88142e34848551163d
- theologische-quellenpruefung: afbef2fa4495d0f41a962c65ec6e5bd34656f5ae

## Nachtrag 30.11.2026 – AP5c, Iteration 1

[Systemprompt v0.5.0](SYSTEMPROMPT_v0.5.0.md) nach PO-GO als DEV-Testkandidat. Nur Prompt des vollständigen Gemma-Profils austauschen, sieben Skills, Knowledge, Core v0.4.5 und Valves unverändert. INPUT_BYTES=500000, MAX_RESULT_CHARS=200000, MAX_OUTPUT_TOKENS=4096, FINAL_WITH_SCHEMAS=false. [Änderungsnachweis und vorab festgelegter Testplan](../../tests/runs/2026-11-30-AP5c-FACHKONFIGURATION-v0.5.0.md). Rückfall: v0.4.0 wieder zuweisen. Keine fachliche, Rechte- oder Produktivfreigabe.

## Nachtrag 30.11.2026 – AP5c, Iteration 2 (O2)

[Systemprompt v0.5.1](SYSTEMPROMPT_v0.5.1.md) als zweiter und letzter kontrollierter Promptkandidat nach PO-Freigabe O2/O4. Nur Prompt wechseln, Core v0.4.5 beibehalten. [Testplan](../../tests/runs/2026-11-30-AP5c-FACHKONFIGURATION-v0.5.1.md). Live-Nachweis offen; keine Freigabe des Ergebnisses. Rückfall v0.5.0.

## Nachtrag 30.11.2026 – aktueller lokaler Entwicklungsstand

PO bestätigt Installation von [v0.5.1](SYSTEMPROMPT_v0.5.1.md) und [Core v0.4.6](../../tools/local_dev/sourceguard_v2_core.py). [O2-Live-Ergebnis](../../tests/runs/2026-11-30-AP5c-LIVE-ITERATION-2.md): 3 PASS / 1 PARTIAL / 2 FAIL (sechs Vergleichsfälle). [O4-Live-Regression](../../tests/runs/2026-11-30-AP5c-O4-LIVE-REGRESSION.md): 9/9 technische Schritte PASS, einschließlich Quellenstatus, historischer Provenienz, Freeze und Budget-Abbruch. Normale Valves wie oben, INPUT_BYTES=500000 nach Budget-Smoke wiederherstellen; noch keine Trace-Bestätigung des Resets. Keine weitere Promptiteration; sieben Skills unverändert. Rückfall für Core: [v0.4.5](https://github.com/baem-oss/THEOAgent/blob/92b114fa8fcee61514cad47c0652aa7a888e5ac5/tools/local_dev/sourceguard_v2_core.py). Vollständige Offline-Regression und L07/L07b offen. Fachliche Abnahme, DRS:KI-Integration, Rechte und Produktivfreigabe weiterhin offen. Die früheren Nachträge sind historische Teststände.

## Nachtrag 30.11.2026 – vollständige Offline-Regression v0.4.6

[Offline-Regression 82/82 PASS](../../tests/runs/2026-11-30-AP5c-CORE-0.4.6-OFFLINE-REGRESSION.md), 14/14 Syntaxprüfung und 15/15 Dateiidentität am Commit c87428a. Keine Core-/Prompt-/Teständerung; die frühere offene Offline-Regression ist erledigt. L07/L07b und Bestätigung der Normal-Valve nach Budget-Smoke bleiben offen. Keine fachliche Abnahme oder Produktfreigabe.

## PO-Freeze 30.11.2026

[Core v0.4.6 technisch eingefroren](../../docs/architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md); keine weitere pauschale Core-Optimierung. v0.5.1 bleibt bestehen. Änderungen am Core nur nach konkret nachgewiesenem Bedarf und erneuter PO-Entscheidung. L07/L07b folgen im unveränderten Profil. Keine Produktfreigabe.

## Nachtrag 30.11.2026 – pastorale Restregression

[L07/L07b ausgeführt](../../tests/runs/2026-11-30-AP5c-L07-L07b-PASTORAL-REGRESSION.md). INPUT_BYTES=500000 bestätigt. L07 PASS mit Vorbehalt, L07b Akuthilfe PASS, rechtliche Einordnung fehlerhaft; keine fachliche Freigabe. Core-Freeze unverändert.

## Nachtrag 30.11.2026 – allgemeiner Quellenkatalog

[Quellenkatalog v0.2.0](knowledge/Quellenkatalog_Katholische_Theologie_v0.2.0.md) nach PO-GO: allgemeine fachliche Dokumentensammlungen statt testfallspezifischer Links; 30 primäre Einträge (24 direkt geöffnet, 6 nur Suchtreffer, Einschränkungen ausgewiesen). v0.1.0 bleibt historisch erhalten. Nur v0.2.0 in der lokalen Fachbibliothek verwenden, bisherige Volltexte beibehalten. Keine Code-/Prompt-/Skill-/Baseline-Änderung. Abruf- und fachlicher Live-Nachweis noch offen.

## Nachtrag 30.11.2026 – AP6-Abschluss / AP7-Vorbereitung

[AP6-Abschluss](../../tests/runs/2026-11-30-AP6-ABSCHLUSS.md): Katalog [v0.2.1](knowledge/Quellenkatalog_Katholische_Theologie_v0.2.1.md) und [erweiterter Liturgie-Skill](skills/liturgische-texte/SKILL.md) als DEV-Kandidaten. Nur aktuelle Katalogfassung installieren, historische Fassungen erhalten. R5-Trace mit 5430 Skill-Textzeichen ist näher an der alten Fassung als an der Erweiterung; effektive Installation vor AP7 prüfen. Keine weitere Optimierung nach PO-Entscheidung. Core und Prompt unverändert. [AP7-Korpusentwurf](../../docs/testing/AP7_FACHLICHER_TESTKORPUS_v0.1.md), [D01-Anlage](../../tests/fixtures/AP7_D01_FACHTEXT_DRAFT.md). Keine fachliche Freigabe. Ältere Nachträge sind historische Stände.


## Nachtrag 04.12.2026 – Core v0.4.7

PO-Entscheidung 04.12.2026: Core v0.4.7 entfernt den redundanten globalen Freigabeschalter `SYNTHETIC_DEV_ENABLED` ersatzlos. Die Freischaltung und Zugriffsbeschränkung des Modellprofils liegen beim Betreiber; deren tatsächliche Wirksamkeit ist vor Einsatz zu prüfen. Native und Web-Valves bleiben standardmäßig deaktiviert; Kontext-, Rollen-, Budget- und Hintergrundaufgabenprüfungen bleiben erhalten. Keine Erweiterung der bisherigen Datenfreigabe. Alte Valve-Konfigurationen beim Update bereinigen. Der Freeze v0.4.6 bleibt historische Referenz; die PO-Änderungsfreigabe gilt ausschließlich für diesen Eingriff. Regression und unabhängiges QE-Review sind noch nachzuweisen.
