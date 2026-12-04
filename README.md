# THEOAgent – Praxiserprobung in DRS:KI

**Stand:** 04.12.2026 · **Status:** Bereitstellungsvorbereitung, noch keine Einsatzfreigabe

Dieses Paket richtet sich an das Betreuungsteam der Praxiserprobung in DRS:KI. Es enthält die Komponenten zur technischen Bereitstellung sowie die Unterlagen für die Begleitung der Testanwender. Die Testanwender wählen ihre Aufgaben selbst. Es gibt keine vorgegebenen Testfälle.

Das Betreuungsteam koordiniert die Bereitstellung mit den technisch Verantwortlichen, organisiert den Zugang und die Einführung, begleitet die Teilnehmenden, nimmt Rückmeldungen entgegen und koordiniert deren Auswertung mit dem Projektteam. Technische Arbeiten, die Administratorrechte erfordern, werden durch entsprechend berechtigte Personen durchgeführt. Freigabeentscheidungen bleiben beim PO und beim Betreiber im jeweiligen Zuständigkeitsbereich.

## 1. Technische Komponenten

| Bestandteil | Datei / Ordner |
|---|---|
| SourceGuard Core v0.4.7 (OpenWebUI-Pipe) | [sourceguard_v2_core.py](Installation/sourceguard_v2_core.py) |
| Systemprompt v0.5.3 | [SYSTEMPROMPT_v0.5.3.md](Installation/SYSTEMPROMPT_v0.5.3.md) |
| Neun Fachskills | [Installation/skills](Installation/skills/) |
| Quellenkatalog v0.2.2 | [Quellenkatalog](Installation/knowledge/Quellenkatalog_Katholische_Theologie_v0.2.2.md) |

Der Quellenkatalog entspricht unverändert dem Entwicklungsstand vom 02.12.2026. SourceGuard Core v0.4.7 entfernt am 04.12.2026 den globalen Freigabeschalter; die Betreiberfreischaltung des Modellprofils ist vor Einsatz zu überprüfen. Am 04.12.2026 wurden der Skill [Hermeneutik und Menschenbild](Installation/skills/hermeneutik/SKILL.md) aus THEOBald 1.2.3 (THEOAgent-Branch `drs-ki-test`, Commit `5e43ff1678ac0192295a66b6f1b50d33541294ad`) und dessen verbindliche Aktivierungsregel im Systemprompt v0.5.3 ergänzt. Die technische Referenzumgebung ist OpenWebUI 0.11.4. Die Kompatibilität mit der tatsächlichen DRS:KI-Instanz ist noch nachzuweisen.

## 2. Technische Einrichtung in DRS:KI DEV

Dieser Abschnitt richtet sich an die technisch Verantwortlichen im Betreuungsteam bzw. beim Betreiber.

1. Betreiberfreigabe, Plattformversion, zulässige Datenflüsse und Berechtigungen mit dem Projektteam klären.
2. SourceGuard Core als OpenWebUI-Pipe bereitstellen. Python-Abhängigkeiten: pydantic und jsonschema; die verwendeten OpenWebUI-Schnittstellen müssen verfügbar sein.
3. Separates THEOAgent-Erprobungsprofil auf Basis der Pipe einrichten. Systemprompt und die neun mitgelieferten Skills zuweisen. Den neuen Skill unter dem Anzeigenamen `THEOAgent - Hermeneutik und Menschenbild` zuweisen; seine interne Kennung ist `hermeneutik`. Keine älteren SourceGuard-Funktionen zusätzlich anbinden.
4. Zugelassene Fachbibliothek zuweisen und den mitgelieferten Quellenkatalog darin aufnehmen. Die Volltextbestände sind gesondert bereitzustellen (siehe Abschnitt 3).
5. Pipe-Einstellungen gemäß folgender Tabelle prüfen und konfigurieren.

| Einstellung | Wert bzw. Voraussetzung |
|---|---|
| TARGET_MODEL_ID | Lokale Referenz: google/gemma-4-31b-it; zugelassene tatsächliche Modell-ID in DRS:KI bestätigen |
| ENABLE_NATIVE_TOOLS | true erst nach Prüfung des autorisierten Skill-/Knowledge-Zugriffs |
| ENABLE_WEB_TOOLS | true erst nach Prüfung und Freigabe des Webpfads |
| INPUT_BYTES | 500000 (lokale Testreferenz) |
| MAX_RESULT_CHARS | 200000 (lokale Testreferenz) |
| MAX_OUTPUT_TOKENS | 4096 |
| FINAL_WITH_SCHEMAS | false |
| SHOW_DIAGNOSTICS | true für die Erprobung nach Prüfung der zulässigen Diagnoseinhalte |

Benötigte native Werkzeuge: view_skill, list_knowledge, grep_knowledge_files, query_knowledge_files, view_knowledge_file. Für die Webrecherche: search_web und fetch_url. Tatsächliche Schemas, Aufrufbarkeit und Berechtigungen prüfen; fehlende Schnittstellen an das Projektteam melden.

Die Freigabe und Zugriffsbeschränkung des Erprobungsprofils erfolgen durch den Betreiber. Die Entfernung des globalen Schalters erweitert die bisherige Datenfreigabe nicht; reale vertrauliche oder personenbezogene Daten bleiben ohne gesonderte Freigabe ausgeschlossen. Alte Valve-Konfigurationen beim Update bereinigen. Automatische Dokument-/RAG-Verarbeitung, Hintergrundaufgaben, Modellzugriffe und Datenflüsse vor der Pipe sind gesondert zu prüfen. Keine Schutzmechanismen umgehen.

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

## 5. Vorbereitung der Erprobung durch das Betreuungsteam

- Regression des Core v0.4.7 und unabhängiges QE-Review nachweisen. Technische Integration und notwendige Schutz-/Funktionstests mit dem Projektteam abschließen. Modell, Skills, Knowledge, Webpfad und Dokumentenverarbeitung prüfen. Insbesondere die tatsächliche Zuweisung und den Abruf des neuen Hermeneutik-Skills bei Predigtvorbereitung, Bibelauslegung und Predigtprüfung sowie die Vermeidung defizitorientierter Zielgruppenstereotype prüfen (technische/fachliche Integrationstests des Betreuungsteams, keine Pflichtaufgaben für Testanwender).
- Prüfen, ob die technische Diagnose sichtbar ist und die Kopierfunktion der Antwort sie vollständig mitliefert. Die ursprüngliche Nutzerfrage wird separat kopiert.
- Zulässigen Datenumfang (einschließlich eigener Vorlagen) und sichere Weitergabe der Rückmeldungen einschließlich Diagnose klären. Der Schutz vertraulicher Informationen hat Vorrang vor Vollständigkeit; nicht freigegebene Inhalte dürfen nicht übermittelt werden.
- Zugang, Ansprechpartner, Erprobungszeitraum und Rückmeldekanal festlegen und die organisatorischen Angaben im Leitfaden ergänzen. E-Mail, vorhandenes Ticketsystem oder Rückmeldeformular sind mögliche Wege; die Entscheidung ist offen. Der gewählte Kanal muss lange Texte und unverfälschte Diagnoseblöcke aufnehmen können, berechtigten Zugriff, Speicherung und Löschung regeln sowie Rückfragen und Nachverfolgung bei geringem Aufwand ermöglichen.
- PO-Endabnahme des Leitfadens und PO-/Betreiberfreigabe für die Erprobung einholen; freigegebene Unterlagen bereitstellen und Zugriff auf die ausgewählten Testanwender begrenzen. Die Nutzung des Erprobungsprofils mit realen vertraulichen Arbeitsmaterialien ist nicht freigegeben.

Während der Erprobung begleitet das Betreuungsteam die Teilnehmenden bei organisatorischen und technischen Fragen, nimmt positive wie negative Rückmeldungen entgegen und leitet sie über den vereinbarten, zulässigen Weg zur Auswertung weiter. Es gibt keine zusätzlichen Testaufgaben oder Mindestzahlen vor. Zum Abschluss bündelt es die Erfahrungen und die Gesamteinschätzungen der Teilnehmenden gemeinsam mit dem Projektteam.

Erst nach Erfüllung der Voraussetzungen beginnt die fachliche Praxiserprobung. Die Bereitstellung dieses Pakets ist keine Produktiv- oder Einsatzfreigabe.

Bei technischen Abweichungen oder fehlenden Komponenten bitte das Projektteam kontaktieren, bevor die Erprobung beginnt.
