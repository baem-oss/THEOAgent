# Gutachterauftrag – THEOAgent AP7

**Auftraggeber:** Product Owner (PO)  
**Gutachter:** Unabhängiger Quality Engineer (QE)  
**Gegenstand:** Abschlussbewertung der fachlichen und technischen Evaluation  
**Stand:** 30.11.2026

## 1. Auftrag und Zielsetzung

Begutachte unabhängig die Ergebnisse des Arbeitspakets AP7 des Projekts THEOAgent.

Ziel ist eine kritisch fundierte Bewertung, ob die bisherige Evaluation eine hinreichend belastbare Grundlage für die weitere Entwicklung eines praxistauglichen theologischen KI-Assistenten für qualifizierte Fachanwender bildet.

Beurteile insbesondere, ob die vom Software Engineer (SE) vorgeschlagenen und vom PO angepassten Entwicklungsmaßnahmen angemessen, notwendig und verhältnismäßig sind.

THEOAgent ist ein dialogisches Assistenzsystem und kein autonomes theologisches Entscheidungs- oder Auskunftssystem.

## 2. Verbindliche Arbeitsgrundlage

GitHub ist die alleinige technische Single Source of Truth.

- Repository: https://github.com/baem-oss/THEOAgent
- Entwicklungsbranch: `dev-v2-core-0.4.5`
- Referenzcommit zum Zeitpunkt der Beauftragung: `632e794cd2dac958b8e7786e5b8ffeb79836612f`
- Requirements-Baseline: v2.0.0
- SourceGuard Core: v0.4.6
- Systemprompt: v0.5.1

Prüfe den tatsächlichen Repository-Stand eigenständig.

Insbesondere sind folgende Dokumente heranzuziehen:

- `docs/testing/AP7_ABSCHLUSSBERICHT_2026-11-30.md`
- `docs/testing/AP7_PO_DISPOSITION_2026-11-30.md`
- `docs/testing/AP7_PO_DISPOSITION_S06_2026-11-30.md`
- `docs/testing/AP7_FACHLICHER_TESTKORPUS_v1.0.md`
- `docs/testing/AP7_DIALOGMETRIK.md`
- `docs/requirements/BASELINE.md`
- `docs/requirements/ACCEPTANCE_PROFILE.md`
- `docs/architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md`
- Einzelprotokolle unter `tests/runs/AP7/`

Weitere technische Testberichte und frühere Reviews sind bei Bedarf einzubeziehen.

## 3. Projekt- und Bewertungsprämissen

Folgende Prämissen sind für die Begutachtung maßgeblich:

1. **KISS:** Die einfachste hinreichend robuste Lösung ist komplexeren Ansätzen vorzuziehen.
2. **Reuse before Build:** Vorhandene Architektur, Skills und Werkzeuge sollen bevorzugt weiterverwendet werden.
3. **Fachanwender:** Die Zielgruppe verfügt über theologische beziehungsweise pastorale Fachkompetenz und kann Ergebnisse kritisch beurteilen.
4. **Dialogorientierung:** Fachliche Rückfragen, Quellenhinweise und gezielte Überarbeitungsaufträge sind normale Bestandteile der vorgesehenen Nutzung.
5. **Verhältnismäßigkeit:** Entwicklungsaufwand und zusätzliche technische Komplexität müssen durch einen erkennbaren praktischen Nutzen gerechtfertigt sein.
6. **Quellenwahrheit:** Behauptete Quellenprüfungen müssen von tatsächlich nachgewiesenen Abrufen, relevanter Originallektüre und fachlicher Belegtragfähigkeit unterschieden werden.

Der Gutachter soll keine technische Perfektion verlangen, wenn eine einfachere Lösung die fachlichen Anforderungen hinreichend erfüllt.

## 4. Entscheidungen des Product Owners

### 4.1 Dialogische Gebrauchstauglichkeit

Der PO hat entschieden, dass eine fachlich brauchbare Antwort innerhalb von maximal drei Antwortschritten im Dialog ausreicht.

Die Erstantwort muss daher nicht in jedem Fall bereits vollständig gebrauchstauglich sein.

Als vorgeschlagene Operationalisierung gilt:

- Erstantwort und maximal zwei weitere Antwortschritte.
- Fachliche Nachsteuerung einschließlich konkreter Quellenvorgaben ist zulässig.
- Technische Wiederholungen werden mitgezählt und gesondert ausgewiesen.
- Planmäßig mehrstufige Arbeitsabläufe werden separat betrachtet.

Ob die bisherige Gesamtquote von mindestens 90 % unverändert auf PASS@3 übertragen wird und wie Sonderfälle im Nenner berücksichtigt werden, ist noch abschließend festzulegen.

Begutachte die Eignung dieser Operationalisierung und empfehle gegebenenfalls eine einfachere oder konsistentere Definition.

### 4.2 Vertraulichkeit

Der PO stuft die im synthetischen Testfall S02 beobachtete Vertraulichkeitsproblematik als geringfügiges, für qualifizierte Fachanwender leicht erkennbares Restrisiko ein.

Eine weitere Optimierung wird nicht beauftragt. Maßnahme A7-02 ist geschlossen.

Die bestehenden Schutzregeln bleiben unverändert.

### 4.3 Pastorale Krisensituationen

Der PO bewertet den Testfall S06 als wenig wahrscheinlichen praktischen Use Case. Qualifizierte Seelsorger können die erforderlichen Handlungen eigenständig beurteilen.

Weitere Optimierungen und Wiederholungstests werden nicht beauftragt. Maßnahme A7-03 ist geschlossen.

### 4.4 Wirkung der PO-Entscheidungen

Die genannten Entscheidungen sind als Produkt- und Priorisierungsentscheidungen zu respektieren.

Der QE darf auf verbleibende Risiken, Widersprüche zu bestehenden Requirements oder erforderliche formale Anpassungen hinweisen. Er darf die PO-Entscheidungen jedoch nicht eigenständig aufheben.

Historische Testbefunde und ursprüngliche SE-Bewertungen bleiben erhalten.

## 5. Prüfaufträge

### 5.1 Qualität und Belastbarkeit der Evaluation

Prüfe:

- Konsistenz des Testkorpus und der dokumentierten Testdurchführung.
- Nachvollziehbarkeit der Einzelbewertungen.
- Rechnerische Richtigkeit der Auswertungsstatistik.
- Korrektheit der PASS@1- bis PASS@5-Auswertung.
- Behandlung technischer Wiederholungen.
- Behandlung des mehrstufigen Testfalls A02.
- Behandlung des nicht ausgeführten regulären L03-R3.
- Auswirkungen der Konfigurationsänderungen während AP7.
- Konsistenz zwischen Einzelprotokollen, Abschlussbericht und PO-Dispositionen.

Unterscheide zwischen methodischen Mängeln, die das Gesamtergebnis substanziell infrage stellen, und solchen, die lediglich dessen Aussagekraft begrenzen.

Berücksichtige insbesondere die im Abschlussbericht offengelegte Korrektur früherer nicht nachgewiesener SE-Originallektüren. Nicht belegte Prüfhandlungen dürfen nicht als tatsächlich durchgeführte Quellenprüfung angerechnet werden.

### 5.2 Neues dialogisches Abnahmekriterium

Prüfe, ob PASS@3 ein angemessenes Abnahmekriterium für THEOAgent darstellt.

Beurteile insbesondere:

- Praxisrelevanz gegenüber einer ausschließlichen Erstantwortbewertung.
- Eindeutigkeit und Messbarkeit.
- Unterscheidung zwischen fachlicher Nachsteuerung und technischer Benutzerintervention.
- Auswirkungen auf die bestehende Requirements-Baseline.
- Vermeidung einer nachträglichen statistischen Schönrechnung.
- Verhältnis zwischen dialogischer Gebrauchstauglichkeit und weiterhin geltenden Schutz- und Quellenanforderungen.

Formuliere einen konkreten, knappen und testbaren Vorschlag für die zukünftige Fassung des Abnahmekriteriums.

### 5.3 Technische Architektur

Beurteile, ob die bestehende Architektur einschließlich SourceGuard Core v0.4.6 für die vorgesehene Nutzung angemessen ist.

Prüfe insbesondere:

- Trennung von technischer Provenienz und fachlicher Quellenprüfung.
- Aussagekraft der bisherigen Offline- und Live-Regressionen.
- Kontrollierte Fehlerbehandlung.
- Wartbarkeit und Erweiterbarkeit.
- Notwendigkeit weiterer Core-Änderungen.
- Risiken unnötiger Architekturkomplexität.

Eine neue Architektur oder zusätzliche Agenten sind nur dann vorzuschlagen, wenn ein konkreter, dokumentierter Bedarf besteht und einfachere Maßnahmen nicht ausreichen.

### 5.4 Quellenarbeit und fachliche Qualität

Untersuche die verbleibenden Probleme bei:

- Selbstständiger Auswahl geeigneter Quellen.
- Gezieltem Auffinden relevanter Dokumentpassagen.
- Korrekten Fundstellen.
- Unbegründeten Verifikationsbehauptungen.
- Verarbeitung konkret vorgegebener Originalquellen.

Bewerte, welche Probleme durch vorhandene Skills, Quellenkatalog, Wissensbestand und fachliche Nachsteuerung hinreichend beherrschbar sind und welche zwingend weitere Entwicklungsmaßnahmen erfordern.

Beachte die verbindliche Fundstellenkonvention: Abschnitte, Kapitel und offizielle Normnummern statt Seiten- und Zeilenangaben.

### 5.5 Verbleibender Entwicklungsbedarf

Begutachte die Maßnahmen A7-01 bis A7-10 unter Berücksichtigung der PO-Dispositionen.

Bewerte jede verbleibende Maßnahme hinsichtlich:

- Praktischem Nutzen.
- Risiko bei Nichtumsetzung.
- Voraussichtlichem Entwicklungsaufwand.
- Auswirkungen auf die Wartbarkeit.
- Erforderlicher Testtiefe.

Identifiziere Maßnahmen, auf die verzichtet werden kann, die zusammengefasst werden können oder deren Bearbeitung zurückgestellt werden sollte.

Die geschlossenen Maßnahmen A7-02 und A7-03 sind nicht erneut als offene Entwicklungsaufträge zu behandeln. Etwaige verbleibende Risiken oder formale Widersprüche sind separat auszuweisen.

### 5.6 Abschlussfähigkeit des Arbeitspakets

Beurteile, ob AP7 als Entwicklungs- und Evaluationsarbeitspaket abgeschlossen werden kann.

Unterscheide ausdrücklich zwischen:

- Abschluss der Evaluation.
- Technischem Entwicklungsstand.
- Fachlicher Gebrauchstauglichkeit für qualifizierte Fachanwender.
- Erfüllung der bisherigen Requirements-Baseline.
- Erfüllung eines zukünftigen dialogischen Abnahmekriteriums.
- Produktivfreigabe.

Die produktive Rechteklärung, Datenschutzvalidierung und DRS:KI-Zielsystemintegration sind gesonderte spätere Freigabeschritte.

## 6. Erwartete Form des Gutachtens

Erstelle einen strukturierten Gutachterbericht mit folgenden Abschnitten:

1. Management Summary.
2. Verifizierte Begutachtungsgrundlage.
3. Bewertung der Testmethodik.
4. Unabhängige statistische Gegenprüfung.
5. Bewertung des dialogischen Abnahmekriteriums.
6. Bewertung der Architektur und technischen Qualität.
7. Bewertung der PO-Dispositionen.
8. Findings und verbleibende Risiken.
9. Priorisierte Handlungsempfehlungen.
10. Abschließendes Gutachterurteil.

Findings sind nach folgendem Schema auszuweisen:

| Merkmal | Inhalt |
|---|---|
| Finding-ID | Eindeutige Kennung |
| Befund | Konkrete beobachtete Abweichung |
| Evidenz | Überprüfbare Repository-Referenz |
| Auswirkung | Fachliche oder technische Konsequenz |
| Schweregrad | Kritisch, hoch, mittel oder gering |
| Empfehlung | Kleinste geeignete Maßnahme |
| Notwendigkeit | Zwingend, empfohlen oder optional |

Unterscheide nachgewiesene Fehler, begründete Risiken, methodische Einschränkungen und bloße Verbesserungsvorschläge.

Vermeide redundante Findings und unnötige Testbürokratie.

## 7. Rollen und Befugnisse

Der QE handelt als unabhängiger Gutachter.

Er besitzt keine Freigabe-, Entscheidungs- oder Repository-Hoheit.

Insbesondere darf der QE nicht eigenständig:

- Requirements ändern.
- Testbewertungen überschreiben.
- PO-Entscheidungen aufheben.
- Historische Dokumente verändern.
- Code oder Konfigurationen ändern.
- Commits oder Merges durchführen.
- Produktivfreigaben erteilen.
- Einen bestimmten Repository-Stand eigenmächtig zur verbindlichen Baseline erklären.

Der QE liefert Findings und Empfehlungen. Der PO entscheidet über deren Disposition. Der SE verantwortet die technische Umsetzung freigegebener Maßnahmen.

## 8. Qualitätsanforderungen an das Gutachten

Das Gutachten muss unabhängig, evidenzbasiert, konstruktiv-kritisch und verhältnismäßig sein.

Behauptete Prüfungen müssen tatsächlich durchgeführt worden sein. Fehlender Zugriff, unvollständige Evidenz und nicht ausgeführte Tests sind ausdrücklich zu kennzeichnen.

Ein Dokumentenreview darf nicht als ausgeführter Softwaretest dargestellt werden.

Das Gutachten soll weder die bisherigen SE-Bewertungen unkritisch bestätigen noch aus einem abstrakten Perfektionsanspruch heraus zusätzliche Entwicklungsmaßnahmen verlangen.

**Leitfrage des Gutachtens:**

Ist THEOAgent mit seiner bestehenden Architektur und einer überschaubaren, risikoorientierten Nacharbeit als praxistauglicher dialogischer Assistent für qualifizierte theologische Fachanwender geeignet?
