# THEOAgent – Praxiserprobung in DRS:KI

**Stand:** 11.12.2026 · **Status:** Vorbereitung der Praxiserprobung; Beginn nach Freigabe

Diese Anleitung richtet sich an das Team, das die Praxiserprobung von THEOAgent vorbereitet und begleitet. Sie erläutert, welche Komponenten benötigt werden, wie THEOAgent eingerichtet wird und welche organisatorischen Aufgaben anstehen.

Die Teilnehmenden nutzen THEOAgent für selbst gewählte theologische und pastorale Aufgaben. Es gibt keine vorgegebenen Testfälle und keine Mindestzahl an Rückmeldungen.

Das Betreuungsteam organisiert den Zugang, führt die Teilnehmenden in die Nutzung ein, beantwortet organisatorische Fragen und sammelt Rückmeldungen. Die technischen Verantwortlichen richten THEOAgent ein. Das Projektteam unterstützt bei fachlichen und technischen Fragen; der Betreiber entscheidet über die zulässige Nutzung der Plattform.

## 1. Was wird für die Einrichtung benötigt?

| Bestandteil | Zweck und Datei |
|---|---|
| SourceGuard Core v0.4.7 | Steuert die Modell- und Werkzeugaufrufe und macht Quellenabrufe nachvollziehbar: [Python-Datei](Installation/sourceguard_v2_core.py) |
| Systemprompt v0.5.3 | Grundlegende Arbeitsanweisungen für THEOAgent: [Systemprompt](Installation/SYSTEMPROMPT_v0.5.3.md) |
| Neun Fachskills | Ergänzende Arbeitsanweisungen für spezielle theologische Aufgaben: [Skill-Dateien](Installation/skills/) |
| Quellenkatalog v0.2.2 | Verzeichnis wichtiger theologischer und kirchlicher Quellen: [Quellenkatalog](Installation/knowledge/Quellenkatalog_Katholische_Theologie_v0.2.2.md) |

Die Komponenten sind für OpenWebUI 0.11.4 vorbereitet. Die technischen Verantwortlichen prüfen gemeinsam mit dem Projektteam, ob sie in der eingesetzten DRS:KI-Umgebung funktionieren.

## 2. THEOAgent technisch einrichten

Dieser Abschnitt richtet sich an Personen mit den erforderlichen Administrationsrechten in DRS:KI.

1. SourceGuard Core als OpenWebUI-Pipe einrichten. Die Python-Bibliotheken `pydantic` und `jsonschema` müssen verfügbar sein.
2. Ein eigenes Modellprofil für THEOAgent auf Basis dieser Pipe anlegen und den mitgelieferten Systemprompt eintragen.
3. Die neun Fachskills aus dem Installationsordner einzeln anlegen und dem Modellprofil zuweisen. Die interne Kennung steht jeweils im Kopf der Skill-Datei. Dem Skill `hermeneutik` den Anzeigenamen `THEOAgent - Hermeneutik und Menschenbild` geben.
4. Die für THEOAgent vorgesehene Fachbibliothek zuweisen und den Quellenkatalog aufnehmen (siehe Abschnitt 3).
5. Die Einstellungen der Pipe anhand der folgenden Tabelle vornehmen.
6. Das Modellprofil zunächst nur für die an der Einrichtung beteiligten Personen zugänglich machen. Nach erfolgreicher Funktionsprüfung und Freigabe erhalten die ausgewählten Testanwender Zugang.

### Einstellungen der Pipe

| Einstellung | Wert | Bedeutung |
|---|---|---|
| `TARGET_MODEL_ID` | Zugelassene Modell-ID in DRS:KI; Referenz: `google/gemma-4-31b-it` | Sprachmodell, das THEOAgent verwendet |
| `ENABLE_NATIVE_TOOLS` | `true`, wenn der Zugriff auf die zugewiesenen Skills und die Fachbibliothek geprüft und erlaubt ist | Nutzung interner Recherchewerkzeuge |
| `ENABLE_WEB_TOOLS` | `true`, wenn die Webrecherche einschließlich der Übermittlung von Suchanfragen freigegeben und technisch geprüft ist | Recherche im Internet |
| `INPUT_BYTES` | `500000` | Maximale Größe der Eingabe in Byte |
| `MAX_RESULT_CHARS` | `200000` | Maximale Zeichenzahl pro Werkzeugergebnis |
| `MAX_OUTPUT_TOKENS` | `4096` | Maximale Länge der jeweiligen Modellantwort in Tokens |
| `FINAL_WITH_SCHEMAS` | `false` | Technische Einstellung der abschließenden Antwort |
| `SHOW_DIAGNOSTICS` | `true`, wenn die angezeigten Diagnoseinformationen für die Erprobung zugelassen sind | Zeigt technische Informationen am Ende der Antwort an; sie helfen bei der Fehleranalyse |

Für die internen Werkzeuge müssen `view_skill`, `list_knowledge`, `grep_knowledge_files`, `query_knowledge_files` und `view_knowledge_file` verfügbar sein. Für die Internetrecherche werden `search_web` und `fetch_url` benötigt. Die technischen Verantwortlichen prüfen deren Verfügbarkeit, Schnittstellen und Berechtigungen. Bei Abweichungen unterstützt das Projektteam.

### Empfohlene Einstellungen für die Suche in der Fachbibliothek

THEOAgent nutzt die vorhandenen Suchwerkzeuge von OpenWebUI: die inhaltliche Suche, die gezielte Textsuche und den Abruf der relevanten Originalpassagen. Zusätzliche Retrieval-Software ist für den Einstieg in die Erprobung nicht vorgesehen.

Die folgende Konfiguration ist eine Empfehlung aus der lokalen Erprobung, keine bereits bestätigte DRS:KI-Konfiguration. Der Betreiber prüft zunächst die vorhandene Installation, die Verfügbarkeit des Modells und die Auswirkungen auf andere Anwendungen. Die Dokumenteinstellungen gelten in OpenWebUI installationsweit.

| Einstellung | Empfehlung für die Erprobung |
|---|---|
| Embedding-Modell | `intfloat/multilingual-e5-small` (lokal, SentenceTransformers) |
| Anfragepräfix | `RAG_EMBEDDING_QUERY_PREFIX="query: "` |
| Dokumentpräfix | `RAG_EMBEDDING_CONTENT_PREFIX="passage: "` |
| Hybrid-Suche | Aus |
| Top-K | 5 |
| Top-K Reranker | 5 (bei deaktivierter Hybrid-Suche ohne Bedeutung für die native Vektorsuche) |
| Separates Reranking-Modell | Keines |
| Chunk-Größe / Überlappung | 1000 / 100 Zeichen bei Standard-Textsplitter |
| Dokumentenextraktion | Tika |

Die Leerzeichen am Ende beider Präfixe gehören zum Wert. Der Betreiber stellt das vollständige Embedding-Modell bereit und prüft vor der Neuindexierung, dass die tatsächliche OpenWebUI-Embedding-Funktion ein Testdokument verarbeiten und wiederfinden kann. Bei einem Wechsel des Embedding-Modells oder der Präfixe müssen die betroffenen Vektorindizes neu aufgebaut werden; gleiche Vektordimensionen bedeuten nicht, dass die Indizes kompatibel sind. Vorher Daten und Konfiguration sichern, Auswirkungen und Ressourcenbedarf klären. Die Originaldateien bleiben in ihren bisherigen Formaten (insbesondere PDF). Nach Abschluss die Dateiabdeckung der relevanten Wissenssammlungen und den Zugriff aus dem THEOAgent-Profil prüfen. Eine bloße Abschlussmeldung der Indexierung reicht nicht.

**Bekannte Einschränkung:** Bei OpenWebUI 0.11.4 mit ChromaDB scheiterte die Hybrid-Suche lokal beim vollständigen Abruf einer Wissenssammlung mit rund 45.000 Textabschnitten an `too many SQL variables`. Die reine E5-Vektorsuche lieferte im anschließenden Live-Test verwertbare Treffer; THEOAgent konnte ergänzend per Textsuche die relevante Originalpassage abrufen. Das belegt die grundsätzliche Funktionsfähigkeit dieser lokalen Kombination, nicht die Qualität sämtlicher Suchfälle. Deshalb wird die Hybrid-Suche für den Einstieg nicht empfohlen. Falls DRS:KI andere Komponenten oder Einstellungen verwendet, prüfen die technischen Verantwortlichen deren tatsächliche Funktionsfähigkeit; eine installationsweite Umstellung erfolgt nur mit Zustimmung des Betreibers.

### Welche Daten dürfen verwendet werden?

Vor Beginn der Erprobung muss der Betreiber festlegen, welche Inhalte die Teilnehmenden eingeben oder als Dateien hochladen dürfen und welche Informationen an externe Dienste übermittelt werden dürfen. Dazu gehören auch Suchanfragen, Dokumenteninhalte und technische Informationen in Rückmeldungen.

Beispiele: allgemeine theologische Fragen, eigene Predigtentwürfe und Gottesdienstvorlagen ohne vertrauliche Angaben können im zugelassenen Rahmen verwendet werden. Identifizierbare Seelsorgefälle, vertrauliche Arbeitsunterlagen und personenbezogene Daten dürfen ohne gesonderte Freigabe nicht verarbeitet werden. Auch für geschützte Fachliteratur müssen die Nutzungsrechte geklärt sein.

Die technischen Verantwortlichen prüfen mit dem Betreiber, wie hochgeladene Dokumente verarbeitet werden und welche Dienste dabei Daten erhalten. Die Teilnehmenden müssen vor ihrer ersten Nutzung wissen, welche Inhalte zulässig sind.

## 3. Fachbibliothek bereitstellen

Der Quellenkatalog ist ein Verzeichnis von Rechercheverweisen und ersetzt keine Sammlung von Volltexten. THEOAgent benötigt Zugriff auf die vom Projektteam und Betreiber vorgesehene Fachbibliothek.

Dazu gehören insbesondere aktuelle amtliche kirchliche Quellen (Kirchenrecht, Katechismus, Konzilsdokumente, liturgische Ordnungen und das Direktorium der Diözese Rottenburg-Stuttgart) sowie freigegebene theologische Fachliteratur. Die Beschreibung der vorgesehenen Sammlung findet sich im Dokument „Kuratierter Wissenscorpus“, das beim Projektteam erhältlich ist. Die Volltexte sind gesondert bereitzustellen; sie sind nicht Bestandteil dieses Pakets.

Vor Beginn prüfen, ob THEOAgent die zugewiesenen Dokumente tatsächlich finden und die benötigten Textstellen lesen kann.

## 4. Unterlagen für die Teilnehmenden

Nach Bestätigung durch das Projektteam erhalten die Testanwender diese beiden Dokumente:

| Dokument | Zweck |
|---|---|
| [Fachanwender-Handreichung v1.0.2](Testanwender/THEOAgent_Fachanwender_Handreichung_v1.0.2.md) | Erläutert die Arbeitsweise, Einsatzmöglichkeiten und Grenzen von THEOAgent anhand konkreter Beispiele. |
| [Leitfaden Praxiserprobung v1.0.0](Testanwender/THEOAgent_Leitfaden_Praxiserprobung_v1.0.0.md) | Erläutert den Ablauf der Erprobung und enthält eine Rückmeldevorlage mit Beispiel. |

Eine separate Rückmeldevorlage ist nicht erforderlich.

## 5. Erprobung vorbereiten

### Technische Funktionsprüfung

Die technischen Verantwortlichen prüfen gemeinsam mit dem Projektteam vor der Freischaltung:

- Kann THEOAgent eine einfache Frage beantworten?
- Kann er bei einer Predigtvorbereitung auf seine Fachskills zugreifen?
- Kann er eine konkrete Textstelle aus der Fachbibliothek finden und lesen?
- Funktioniert die Internetrecherche, sofern sie zugelassen ist?
- Kann er ein zulässiges hochgeladenes Dokument lesen?
- Werden die technischen Informationen am Ende der Antwort angezeigt und beim Kopieren der Antwort vollständig übernommen?

Für diese Prüfungen nur zugelassene, nicht vertrauliche Beispiele verwenden. Die Prüfungen dienen der Einrichtung und sind keine Aufgaben für die späteren Testanwender. Das Projektteam bestätigt, dass die bereitgestellte Fassung für die Erprobung geeignet ist.

### Organisation

Das Betreuungsteam legt vor Beginn folgende Punkte fest und ergänzt die Angaben im Leitfaden:

- **Zugang:** Wie gelangen die Teilnehmenden zu THEOAgent?
- **Zeitraum:** Wann beginnt und endet die Erprobung?
- **Ansprechperson:** An wen wenden sich Teilnehmende bei Fragen oder Problemen?
- **Rückmeldeweg:** Wohin senden sie ihre Erfahrungen, beispielsweise per E-Mail oder über ein vorhandenes Rückmeldesystem? Der Weg muss auch längere Antworten und die zugehörigen technischen Informationen aufnehmen können und vertrauliche Angaben schützen.
- **Zulässige Inhalte:** Welche Texte und Dateien dürfen verwendet und welche Informationen in Rückmeldungen weitergegeben werden?

Sobald die technische Einrichtung abgeschlossen ist, das Projektteam und der Betreiber den Beginn bestätigt haben und die organisatorischen Angaben feststehen, kann das Betreuungsteam die Teilnehmenden einladen und die Unterlagen verteilen.

## 6. Erprobung begleiten und abschließen

Während der Erprobung unterstützt das Betreuungsteam die Teilnehmenden bei organisatorischen und technischen Fragen. Es nimmt positive wie negative Rückmeldungen entgegen und leitet sie über den vereinbarten Weg an das Projektteam weiter.

Zum Abschluss sammelt das Betreuungsteam die Gesamteinschätzungen der Teilnehmenden und wertet die Erfahrungen gemeinsam mit dem Projektteam aus.

Ziel ist es, aus der tatsächlichen Nutzung zu lernen: Was hilft bei der theologischen und pastoralen Arbeit? Was funktioniert nicht zuverlässig? Wo muss THEOAgent verbessert werden?
