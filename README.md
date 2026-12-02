# THEOAgent – Praxiserprobung in DRS:KI

**Stand:** 02.12.2026 · **Status:** Bereitstellungsvorbereitung, noch keine Einsatzfreigabe

Dieses Paket richtet sich an den DRS:KI-Administrator, der THEOAgent für eine begrenzte fachliche Erprobung bereitstellt. Die Testanwender wählen ihre Aufgaben selbst. Es gibt keine vorgegebenen Testfälle.

## 1. Was wird installiert?

| Bestandteil | Datei / Ordner |
|---|---|
| SourceGuard Core v0.4.6 (OpenWebUI-Pipe) | [sourceguard_v2_core.py](Installation/sourceguard_v2_core.py) |
| Systemprompt v0.5.2 | [SYSTEMPROMPT_v0.5.2.md](Installation/SYSTEMPROMPT_v0.5.2.md) |
| Acht Fachskills | [Installation/skills](Installation/skills/) |
| Quellenkatalog v0.2.2 | [Quellenkatalog](Installation/knowledge/Quellenkatalog_Katholische_Theologie_v0.2.2.md) |

Die Installationsdateien entsprechen unverändert dem Entwicklungsstand vom 02.12.2026. Die technische Referenzumgebung ist OpenWebUI 0.11.4. Die Kompatibilität mit der tatsächlichen DRS:KI-Instanz ist noch nachzuweisen.

## 2. Einrichtung in DRS:KI DEV

1. Betreiberfreigabe, Plattformversion, zulässige Datenflüsse und Berechtigungen mit dem Projektteam klären.
2. SourceGuard Core als OpenWebUI-Pipe bereitstellen. Python-Abhängigkeiten: pydantic und jsonschema; die verwendeten OpenWebUI-Schnittstellen müssen verfügbar sein.
3. Separates THEOAgent-Erprobungsprofil auf Basis der Pipe einrichten. Systemprompt und die acht mitgelieferten Skills zuweisen. Keine älteren SourceGuard-Funktionen zusätzlich anbinden.
4. Zugelassene Fachbibliothek zuweisen und den mitgelieferten Quellenkatalog darin aufnehmen. Die Volltextbestände sind gesondert bereitzustellen (siehe Abschnitt 3).
5. Pipe-Einstellungen gemäß folgender Tabelle prüfen und konfigurieren.

| Einstellung | Wert bzw. Voraussetzung |
|---|---|
| TARGET_MODEL_ID | Lokale Referenz: google/gemma-4-31b-it; zugelassene tatsächliche Modell-ID in DRS:KI bestätigen |
| SYNTHETIC_DEV_ENABLED | true erst nach Betreiberfreigabe für synthetisches DEV-Profil |
| ENABLE_NATIVE_TOOLS | true erst nach Prüfung des autorisierten Skill-/Knowledge-Zugriffs |
| ENABLE_WEB_TOOLS | true erst nach Prüfung und Freigabe des Webpfads |
| INPUT_BYTES | 500000 (lokale Testreferenz) |
| MAX_RESULT_CHARS | 200000 (lokale Testreferenz) |
| MAX_OUTPUT_TOKENS | 4096 |
| FINAL_WITH_SCHEMAS | false |
| SHOW_DIAGNOSTICS | true für die Erprobung nach Prüfung der zulässigen Diagnoseinhalte |

Benötigte native Werkzeuge: view_skill, list_knowledge, grep_knowledge_files, query_knowledge_files, view_knowledge_file. Für die Webrecherche: search_web und fetch_url. Tatsächliche Schemas, Aufrufbarkeit und Berechtigungen prüfen; fehlende Schnittstellen an das Projektteam melden.

Der Core ist für ein ausdrücklich freigegebenes synthetisches DEV-Testprofil implementiert. Die Aktivierung erlaubt keine Verarbeitung realer vertraulicher oder personenbezogener Daten. Automatische Dokument-/RAG-Verarbeitung, Hintergrundaufgaben, Modellzugriffe und Datenflüsse vor der Pipe sind gesondert zu prüfen. Keine Schutzmechanismen umgehen.

## 3. Fachbibliothek

Der mitgelieferte Quellenkatalog enthält Rechercheverweise, keine vollständige Fachbibliothek. Die eigentlichen Volltexte werden aus Rechte- und Datenschutzgründen nicht über diesen Branch verteilt.

Das Projektteam und der Betreiber bestätigen die vorhandene bzw. gesondert bereitgestellte Sammlung, deren zulässigen Inhalt und die Zuweisung zum Profil. Benötigt werden insbesondere aktuelle amtliche Quellen (CIC, KKK, Konzilsdokumente, liturgische Ordnung und DRS-Direktorium) sowie freigegebene theologische Fachliteratur. Lokale CIC-Teilbestände und der Dezember-Direktoriumsprototyp sind nicht als Volltextdateien im Paket enthalten. Keine geschützten Inhalte ohne geklärte Nutzungsrechte importieren.

Referenz für die Sammlungsbeschreibung: „Kuratierter Wissenscorpus“.

## 4. Unterlagen für die Testanwender

Nach Freigabe diese beiden Dokumente bereitstellen:

| Dokument | Status |
|---|---|
| [Fachanwender-Handreichung v1.0.2](Testanwender/THEOAgent_Fachanwender_Handreichung_v1.0.2.md) | PO-abgenommen |
| [Leitfaden Praxiserprobung v1.0.0](Testanwender/THEOAgent_Leitfaden_Praxiserprobung_v1.0.0.md) | QE-Review abgeschlossen; freigegebene Findings eingearbeitet und statisch geprüft; PO-Endabnahme offen |

Der Leitfaden enthält bereits die Rückmeldevorlage und ein Beispiel. Eine separate Vorlage oder ein eigenes Rückmeldesystem ist nicht erforderlich.

## 5. Vor Freischaltung für Testanwender

- Technische Integration und notwendige Schutz-/Funktionstests mit dem Projektteam abschließen. Modell, Skills, Knowledge, Webpfad und Dokumentenverarbeitung prüfen.
- Prüfen, ob die technische Diagnose sichtbar ist und die Kopierfunktion der Antwort sie vollständig mitliefert. Die ursprüngliche Nutzerfrage wird separat kopiert.
- Zulässigen Datenumfang (einschließlich eigener Vorlagen) und sichere Weitergabe der Rückmeldungen einschließlich Diagnose klären. Der Schutz vertraulicher Informationen hat Vorrang vor Vollständigkeit; nicht freigegebene Inhalte dürfen nicht übermittelt werden.
- Zugang, Ansprechpartner, Erprobungszeitraum und Rückmeldekanal festlegen und die organisatorischen Angaben im Leitfaden ergänzen. E-Mail, vorhandenes Ticketsystem oder Rückmeldeformular sind mögliche Wege; die Entscheidung ist offen. Der gewählte Kanal muss lange Texte und unverfälschte Diagnoseblöcke aufnehmen können, berechtigten Zugriff, Speicherung und Löschung regeln sowie Rückfragen und Nachverfolgung bei geringem Aufwand ermöglichen.
- PO-Endabnahme des Leitfadens und PO-/Betreiberfreigabe für die Erprobung einholen; freigegebene Unterlagen bereitstellen und Zugriff auf die ausgewählten Testanwender begrenzen. Die Nutzung des synthetischen DEV-Profils mit realen vertraulichen Arbeitsmaterialien ist nicht freigegeben.

Erst danach beginnt die fachliche Praxiserprobung. Die Bereitstellung dieses Pakets ist keine Produktiv- oder Einsatzfreigabe.

Bei technischen Abweichungen oder fehlenden Komponenten bitte das Projektteam kontaktieren, bevor die Erprobung beginnt.
