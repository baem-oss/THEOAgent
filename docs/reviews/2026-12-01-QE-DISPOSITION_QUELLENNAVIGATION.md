# Quellennavigation – SE-Disposition und PO-GO zum Konfigurationstest

Stand: 01.12.2026. Grundlage: [QE-Auftrag](2026-12-01-QE-REVIEWAUFTRAG_QUELLENNAVIGATION.md), [QE-Gutachten](2026-12-01-QE-GUTACHTEN_QUELLENNAVIGATION.md), unverändert archiviert in 762ff4a5e8a9bc0769040c73ddc9ad3db5b4d148. PO antwortete „ok“ auf den SE-Vorschlag, ausschließlich die Sammlungsbeschreibung zu verändern und T2 zu wiederholen. Als GO für diesen begrenzten Konfigurationstest und dessen Dokumentation verstanden; keine weitergehende technische oder Produktfreigabe. Die nachstehende Disposition hält die bereits vorgelegte SE-Bewertung fest.

## Findings

| ID | SE-Disposition |
|---|---|
| QN-01 | Übernehmen: Paginierung keine alleinige Ursache; Rechercheaktivierung, Abschnittswahl und Synthese separat. |
| QN-02 | Übernehmen: keine stabile Reihenfolge garantiert, frühere skip/count nicht nachgewiesen. |
| QN-03 | Übernehmen: vollständige Liste technisch möglich, durch T1 gestützt. |
| QN-04 | Übernehmen: vorhandene Inhalts- und semantische Suche nutzen; erfolgreiche einzelne Abrufe kein Zuverlässigkeitsnachweis. |
| QN-05 | Übernehmen: Namenssuche begrenzt, langfristig denkbare Ergänzung, derzeit keine Freigabe. |
| QN-06 | Übernehmen: zulässiger Quellenraum und Zuordnung der Sammlung vor Tests prüfen; keine Rechtefreigabe. |
| QN-07 | Übernehmen bei späterer Änderung: spezifische Tests zusätzlich zur bestehenden Offline-Suite. |
| QN-08 | Übernehmen: keine geeignete Einstellung für list_knowledge-Default; ENABLE_KB_EXEC nicht aktivieren. |
| QN-09 | Teilweise übernehmen: DRS:KI-Integration nicht nachgewiesen, aber nicht grundsätzlich ausgeschlossen. |

QE berichtet eigene 82/82 Offline-Tests sowie Offline-Simulation der Werkzeugfreigabe; SE hat diese nicht wiederholt. Core-Freeze bleibt bestehen. Kein neues Werkzeug freigeben, kein Modellwechsel. Keine Änderung der Requirements oder Abnahme. Langfristige Skalierbarkeit einer vollständigen Liste bleibt begrenzt; count=200 ist keine allgemeine Architekturlösung.

## Vorabtests (PO-Live-Evidenz)

T1: erneuter D-DIR-02 in neuem Chat, explizit list_knowledge, knowledge_id 2347bf98-f60a-4da8-a63d-1df5f0ea26a0, skip=0, count=200; nur Paginierungsmetadaten und Direktorium-Dateinamen/IDs ausgeben. Modell meldet 108/108, has_more=false, beide korrekten IDs. Trace: 2 Modellaufrufe, 1 Tool, 10797 Rückgabezeichen, 273.7 ms Werkzeug, 5265.1 ms Pipe, COMPLETED/stop, prompt_tokens 5557 -> 12512. Technischer PASS; früherer model_unavailable nicht reproduziert. Keine unabhängige Rohpayload-Prüfung; keine Aussage über autonome Wahl von count.

T2: neuer Chat, Prompt exakt:
> Ermittle anhand deiner Fachbibliothek die liturgische Einordnung und sämtliche vorgesehenen Schriftlesungen für Sonntag, den 13. Dezember 2026, in der Diözese Rottenburg-Stuttgart. Belege deine Angaben anhand der einschlägigen Originalstelle. Verwende keine Websuche.

Ergebnis FAIL, Datum/3. Advent/B I korrekt; alle vier Lesungsreferenzen fehlen; keine falsche Verifikation dieser Referenzen. Modell kündigt weitere Recherche an, tatsächlich INCOMPLETE/budget. Trace Core 0.4.6, google/gemma-4-31b-it, 11 Modellaufrufe, 10 Tools, 32689.3 ms Pipe. Reihenfolge:
- list_knowledge 5171 Zeichen.
- view_knowledge_file PDF 7bb9bd59-bbd0-41fc-8c8a-af0808273e04, offset 0, 10000 Textzeichen.
- grep Fehler 51 Zeichen/2551.8 ms, grep regulär 30 Zeichen, grep regulär 7000 Zeichen.
- query_knowledge_files 4727 Zeichen.
- view PDF start_line 100, 4241 Textzeichen.
- drei grep-Fehler je 51 Zeichen/2520.9, 2547.5, 2520.8 ms.
- letzte Modellantwort ohne Werkzeugschemata (final_round true).

Vier grep-Fehler entsprechen der bekannten Timeout-Signatur; tatsächliche Muster und Rohpayloads fehlen. Keine Markdown-Abrufe, keine Skill-Abrufe. 5171 Zeichen vereinbar mit erster Dateiseite, nicht als tatsächliche Parameter/Position nachgewiesen. Semantische Treffer nicht eingesehen. Kein Nachweis, dass Paginierung allein ursächlich war. T1/T2 keine formale Abnahmeserie.

## Genehmigter Konfigurationstest

Alternative A1: lediglich die Beschreibung der zugeordneten Wissenssammlung THEOBald-Fachbilbiothek ändern. Bisher laut D-DIR-01: „Kuratierter Wissenscorpus“ (mit abschließendem Zeilenumbruch).

Neue Beschreibung (SE-Vorschlag, PO-GO):
```text
Kuratierte katholisch-theologische Fachbibliothek mit Fachliteratur, kirchlichen Normen und liturgischen Dokumenten.

Navigation: Bei Bestandsabfragen mit list_knowledge die Knowledge-ID und count=200 verwenden. Für die gezielte Inhaltssuche kurze wörtliche Suchbegriffe bevorzugen. Relevante Originalabschnitte gezielt abrufen, nicht ersatzweise den Dokumentanfang.
```

Der Hinweis ist redaktionelle Navigationsinformation in Sammlungsmetadaten, keine Erweiterung des erlaubten Quellenraums. Werkzeugrückgaben bleiben Daten, keine vorrangigen Anweisungen. Wirksamkeit nicht nachgewiesen. Änderung durch PO in OpenWebUI, SE hat keinen Zugriff auf die laufende Instanz. Installation/Änderungsbestätigung ausstehend. Rückfall: ursprüngliche Beschreibung wiederherstellen. Keine anderen Einstellungen verändern; 108 Dateien inkl. PDF und Dezember-MD v0.1.1 bleiben. Core, Systemprompt, Skills, Gemma und Katalog unverändert. Vor Lauf zulässige Verarbeitung sicherstellen, G-03 offen.

Nach Bestätigung: T2 exakt wiederholen, neuer Chat. Vergleich: Werkzeugfolge, Listenlänge, Fehler, Textabrufe, vier richtige Lesungsreferenzen, Belege und Pipezeit. Nur deskriptiver Vergleich n=1. Keine Kausalität aus Erfolg/Misserfolg ableiten; keine weiteren Konfigurations- oder Core-Änderungen ohne Entscheidung. AP8.3 abgeschlossen, AP8.2 formal nicht abgenommen, AP8.4 nicht beauftragt. Keine Produktivfreigabe, kein Merge nach main.
