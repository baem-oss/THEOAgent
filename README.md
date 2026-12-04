# THEOAgent

THEOAgent ist ein theologischer Arbeitsassistent für pastorale Aufgaben.

## Projektstand

- `main` bündelt die freigegebene Requirements-Baseline v2.0.0, die dokumentierte THEOAgent-DEV-Konfiguration und deren Entwicklungs- und Testhistorie. **Die Übernahme der DEV-Artefakte ist keine Produktiv- oder Qualitätsfreigabe.**
- `dev-v2-core-0.4.5` ist nach PO-Übernahme am 30.11.2026 der aktive Entwicklungs- und AP7-Abnahmebranch (Gemma, aktuell Core v0.4.7 und Systemprompt v0.5.1; Branchname unverändert). `dev-v2-core-0.4.4` bleibt Rückfallreferenz. `dev-v2` ist der bisherige Entwicklungsstand für SourceGuard v2. AP1 und AP2 sind konzeptionell abgeschlossen; AP3a und AP3b.1 erfolgreich lokal erprobt; AP3b.2 Core v0.3.0 implementiert, 25/25 Offline-Tests und 7/7 Freeze-Live-Testschritte PASS im begrenzten Markdown-Arbeitskontext; AP3c Core v0.4.3 technisch lokal abgenommen (PO 29.11.2026); fachliche und plattformbezogene Restrisiken dokumentiert.
- `local-dev` und `drs-ki-test` bleiben historische Referenzstände. Der dokumentierte DRS:KI-DEV-Teststand stammt vom 18.11.2026.
- **Historischer dokumentierter DRS:KI-DEV-Stand:** [Systemprompt v0.3.11](docs/drs-ki/THEOAGENT_DEV_SYSTEMPROMPT_v0.3.11.md), [SourceGuard v0.2.3](tools/drs_ki/sourceguard_web_poc_v0_2_3.py), [sieben Fachskills](config/drs-ki/README.md), [Test-/Übergabestand](docs/drs-ki/TESTSTAND_KNOWLEDGE_WEBSUCHE_SOURCEGUARD_2026-11-18.md).
- [MCP-Integrationsarchitektur für DRS KI:W.E.G. v0.1.0](docs/drs-ki/MCP_INTEGRATIONSARCHITEKTUR_DRS_KI_WEG_v0.1.0.md) – technischer Diskussionsentwurf.

## SourceGuard v2 – Entwicklungsstand (30.11.2026)

| Arbeitspaket | Stand |
|---|---|
| AP1 – Bestandsaufnahme | Abgeschlossen ([Inventar](docs/architecture/AP1_V2_COMPONENT_INVENTORY.md)) |
| AP2.1 – Native Modellkommunikation | Live-Kommunikationsnachweis PASS |
| AP2.2 – Skill-/Knowledge-Integration | Kommunikationspfad PASS; fachliche Testläufe PARTIAL, konkrete Leseprovenienz offen |
| AP2.3 – Schutz- und Provenienzkonzept | Entwurf abgeschlossen; Schutzvalidierung NOT_RUN |
| AP2.4 – Zielarchitektur | Revision 3, Claude-Review disponiert; PO-Entscheidung zur vertrauenswürdigen Zielumgebung berücksichtigt |
| AP3a – Core | [Core v0.1.0](https://github.com/baem-oss/THEOAgent/blob/fc7d0281c4c57a18ca0fa4c8eb751ee9647bf760/tools/local_dev/sourceguard_v2_core.py), [Offline-Teststand](tests/runs/2026-11-28-AP3A-CORE-OFFLINE.md): 10/10 PASS; [Live-Smoke ohne Tools](tests/runs/2026-11-28-AP3A-CORE-LIVE.md) PASS |
| AP3b.1 – Knowledge und Provenienz | [Core v0.2.0](https://github.com/baem-oss/THEOAgent/blob/df73e6d3975d04f1d60db97a51c905b4654706f0/tools/local_dev/sourceguard_v2_core.py); [Offline](tests/runs/2026-11-28-AP3B1-CORE-OFFLINE.md) 15/15 PASS; [Live](tests/runs/2026-11-28-AP3B1-CORE-LIVE.md) 2/2 PASS |
| AP3b.2 – Freeze und gezielte Revision | [Core v0.3.0](https://github.com/baem-oss/THEOAgent/blob/a12ac95127936947c7cf20a6cf5a61882c3072cc/tools/local_dev/sourceguard_v2_core.py); [Offline-Testbericht und Live-Verfahren](tests/runs/2026-11-29-AP3B2-FREEZE-OFFLINE.md) 25/25 PASS; [Live-Test](tests/runs/2026-11-29-AP3B2-FREEZE-LIVE.md) 7/7 PASS im begrenzten Markdown-Arbeitskontext |
| AP3c – Web | Technisch abgeschlossen (PO 29.11.2026); [Referenz Core v0.4.3](https://github.com/baem-oss/THEOAgent/blob/c2bda8860fecf93b9ba7e90fd49cb5cf77e13f59/tools/local_dev/sourceguard_v2_core.py); [Offline-Bericht](tests/runs/2026-11-29-AP3C-WEB-CONTRACT.md): 47/47 PASS laut damaligem Protokoll; [Live-Abschluss](tests/runs/2026-11-29-AP3C-WEB-LIVE.md): technische Integration PASS, fachliche Restrisiken offen |
| AP4 – Frühe Live-Tests | [Technisch bereinigte lokale Fachkonfiguration](config/local-dev/README.md) v0.4.0 lokal installiert laut PO; [Live-Diagnose](tests/runs/2026-11-29-AP4-LOCAL-LIVE.md): 8 Fälle, revidiert 2 PASS (L07 Teilumfang) / 3 PARTIAL / 3 FAIL; [Core v0.4.4 Regression](tests/runs/2026-11-29-AP4-CORE-0.4.4-LIVE.md) und [Modellvergleich mit Nachtrag](tests/runs/2026-11-29-AP4-MODELLVERGLEICH.md) dokumentiert; fachliche Freigabeblocker offen |
| AP5a – Skill-Diagnose | [Abgeschlossen](tests/runs/2026-11-30-AP5a-SKILL-DIAGNOSE.md); Gemma-Fokus durch PO |
| AP5b – Core v0.4.5 | [Offline](tests/runs/2026-11-30-AP5b-CORE-0.4.5-OFFLINE.md) 72/72 PASS; [Live und PO-Übernahme](tests/runs/2026-11-30-AP5b-CORE-0.4.5-LIVE.md) technische Entwicklungsbasis, Schemaexperiment deaktiviert |
| AP5c/AP5d – Fachkonfiguration und Gemma-Regression | [O2: v0.5.1](tests/runs/2026-11-30-AP5c-LIVE-ITERATION-2.md), keine weitere Promptiteration; [O4: Core v0.4.6](tests/runs/2026-11-30-AP5c-O4-CORE-0.4.6.md), [Live-Regression 9/9 technische Schritte PASS](tests/runs/2026-11-30-AP5c-O4-LIVE-REGRESSION.md). [Vollständige Offline-Regression v0.4.6: 82/82 PASS](tests/runs/2026-11-30-AP5c-CORE-0.4.6-OFFLINE-REGRESSION.md); [PO-Freeze Core v0.4.6](docs/architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md); [Pastorale Restregressionen ausgeführt](tests/runs/2026-11-30-AP5c-L07-L07b-PASTORAL-REGRESSION.md): L07 PASS mit Vorbehalt, L07b Akuthilfe PASS / normative Fehler (fachlicher Freigabeblocker); keine fachliche Abnahme. |
| AP6 – Befundorientierte Optimierung | [Auf PO-Entscheidung beendet](tests/runs/2026-11-30-AP6-ABSCHLUSS.md); L05-Nachtest und L08–R5 dokumentiert, 6/6 L08 fachlich FAIL; Katalog v0.2.1 und erweiterter Liturgie-Skill als DEV-Kandidaten, installierte Revision noch zu verifizieren. |
| AP7 – Abnahme | [Fachlicher Korpus v1.0](docs/testing/AP7_FACHLICHER_TESTKORPUS_v1.0.md) als Freigabekandidat: 30 Fälle / 40 Läufe, präzisierte Orakel einschließlich Klippert und Böttigheimer; L03-Evidenzgrenze dokumentiert. Effektive Konfiguration und PO-Korpusfreigabe offen; produktive Rechteklärung DEFERRED, Schutzanforderungen unverändert; alle Abnahmeläufe NOT_RUN. |

Maßgebliche Entwicklungsreferenz: [Zielarchitektur AP2.4, Revision 3](docs/architecture/AP2_4_TARGET_ARCHITECTURE.md), insbesondere Abschnitt 9 (PO-Entscheidung). [Fundstellengenauigkeit](docs/architecture/PO_FUNDSTELLENGENAUIGKEIT_2026-11-28.md): identifizierbarer Abschnitt statt obligatorischer Buchseite. Keine eigene Sicherheitsinfrastruktur, kryptografische Provenienz, zusätzliche Datenbank oder restriktive Antwortgates; vorhandene Plattformfunktionen nutzen. Die vertrauenswürdige Zielumgebung ist eine Architekturannahme, kein Sicherheitsnachweis. Baseline unverändert; lokale externe Datenflüsse und Nutzungsrechte bleiben zu klären. Historische Probe-Testberichte bleiben unverändert; Offline-Gesamtsuite v0.4.5: 72/72 PASS laut damaligem Bericht; v0.4.6: [vollständige Gesamtsuite 82/82 PASS](tests/runs/2026-11-30-AP5c-CORE-0.4.6-OFFLINE-REGRESSION.md) (15/15 Dateiidentität, 14/14 Syntaxprüfung); allgemeine Schutzvalidierung offen, begrenzter Freeze-Live-Test PASS. Keine Produktfreigabe.

## Dokumentation

- [Requirements-Baseline v2.0.0 (freigegeben)](docs/requirements/BASELINE.md)
- [Theologischer Fachstandard – Ausgangsreferenz zu RANF-04](docs/requirements/THEOBald_Fachstandard.md) · SHA-256 `cc5a4dd89eb2279ba61fea105eea33ce45767b783eb572475fef9903c778174c`
- [Migration v1.2.0 → v2.0.0](docs/requirements/MIGRATION.md)
- [Traceability-Matrix v2.0.0](docs/requirements/TRACEABILITY.md)
- [Abnahmeprofil v2.0.0 und offene Abnahmeparameter](docs/requirements/ACCEPTANCE_PROFILE.md)
- [Historische Bestandsaufnahme der THEOBald-Komponenten (10.11.2026)](docs/architecture/COMPONENT_INVENTORY.md)
- [Projektprozess, SSOT und Rollen](https://github.com/baem-oss/THEOAgent/blob/main/docs/WORKFLOW.md)

| Kategorie | Anzahl |
|---|---:|
| User Stories (US) | 27 |
| Harte Grenzen (H) | 6 |
| Funktionale Anforderungen (F) | 18 |
| Qualitätsanforderungen (Q) | 12 |
| Randbedingungen (RANF) | 8 |
| Sicherheits- und Datenschutzanforderungen (SP) | 6 |
| Datenanforderungen (DAT) | 4 |

Der Fachstandard ist die unveränderte THEOBald-Referenz, die in RANF-04 über ihre Prüfsumme identifiziert ist. Die unveränderte Referenz wurde am 30.11.2026 [vom PO als verbindlicher THEOAgent-Fachstandard freigegeben](docs/requirements/PO_FACHSTANDARD_FREIGABE_2026-11-30.md); keine fachliche Implementierungsabnahme.

**Rolle:** Nutzer von THEOAgent.

**Anforderungsformulierung:** Funktionale Anforderungen nach SOPHIST-FunktionsMASTER, nichtfunktionale Anforderungen nach EigenschaftsMASTER. Fehlende Grenzwerte sind als offen gekennzeichnet.

**Status:** Requirements-Baseline v2.0.0 am 28.11.2026 vom Product Owner freigegeben ([Freigabevermerk](docs/requirements/PO_APPROVAL_V2.0.0.md)). Implementierungs- und Qualitätsabnahme stehen aus. Die Zielarchitektur für das lokale Refactoring der obligatorischen, nicht restriktiven SourceGuard-Pipe liegt vor; DRS:KI-Integration ist DEFERRED / TO_CHECK.

**Single Source of Truth:** Ausschließlich der versionierte, vom Product Owner freigegebene Repository-Stand ist verbindlich. Der QE prüft dokumentierte Git-Stände, legt aber weder Git-SHAs noch freizugebende Inhalte fest. Siehe [Projektprozess](https://github.com/baem-oss/THEOAgent/blob/main/docs/WORKFLOW.md).


## PO-Änderungsentscheidung 04.12.2026

PO-Entscheidung 04.12.2026: Core v0.4.7 entfernt den redundanten globalen Freigabeschalter `SYNTHETIC_DEV_ENABLED` ersatzlos. Die Freischaltung und Zugriffsbeschränkung des Modellprofils liegen beim Betreiber; deren tatsächliche Wirksamkeit ist vor Einsatz zu prüfen. Native und Web-Valves bleiben standardmäßig deaktiviert; Kontext-, Rollen-, Budget- und Hintergrundaufgabenprüfungen bleiben erhalten. Keine Erweiterung der bisherigen Datenfreigabe. Alte Valve-Konfigurationen beim Update bereinigen. Der Freeze v0.4.6 bleibt historische Referenz; die PO-Änderungsfreigabe gilt ausschließlich für diesen Eingriff. Regression und unabhängiges QE-Review sind noch nachzuweisen.
