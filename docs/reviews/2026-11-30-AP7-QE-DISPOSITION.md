# AP7 – SE-Disposition zum QE-Gutachten, PO-freigegeben

**Datum:** 30.11.2026  
**Status:** SE-Vorschlag durch PO ausdrücklich freigegeben („PO: Freigabe deines Vorschlags“).  
**Grundlagen:** [Gutachten](2026-11-30-AP7-QE-GUTACHTEN.md), [Gutachterauftrag](2026-11-30-AP7-QE-REVIEWAUFTRAG.md), [AP7-Abschlussbericht](../testing/AP7_ABSCHLUSSBERICHT_2026-11-30.md), [PO-Disposition](../testing/AP7_PO_DISPOSITION_2026-11-30.md), [PO-Disposition S06](../testing/AP7_PO_DISPOSITION_S06_2026-11-30.md).

Das QE-Gutachten wurde als erhalten archiviert (Commit 11ee76e13efca4af3ddf031bc52ae085e70faa59). Die folgende Disposition konsolidiert den im Chat vorgelegten und vom PO freigegebenen SE-Vorschlag; sie ist keine Neufassung des Gutachtens.

## 1. Gesamtbewertung

Gutachten angenommen. Statistische Gegenprüfung und eigener QE-Offline-Lauf 82/82 PASS laut Gutachten bestätigen die bisherige Evaluation im beschriebenen Umfang. Keine erneute SE-Ausführung dieser Tests bei der Ablage. Keine zusätzliche Architektur, Agenten oder aufwendige Verifikationsmechanismen. AP7 nach notwendigen Dokumentationskorrekturen abschließen. Formale Abnahme nach bisheriger Baseline nicht bestanden; keine Produktivfreigabe.

## 2. Findings-Disposition

| ID | Entscheidung | Konsequenz |
|---|---|---|
| G-01 PASS@3 | Teilweise übernommen | Praxisorientierter Dialogmaßstab statt vorab streng standardisierter, generischer Folgeprompts. Konkrete Originalquellen, fachliche Fehlerhinweise und geeignete Gliederungen zulässig. Vollständiges Vorsagen der Sollantwort ist kein eigenständiger Leistungserfolg. Technische Werkzeuganweisungen nicht vorgesehen. |
| G-02 SE-Prüfbehauptungen | Übernommen | Ergänzender Korrekturvermerk auch zur im Abschlussbericht behaupteten, nicht nachgewiesenen erneuten unabhängigen Weblektüre. Begrenztes Audit entscheidender Quellenfälle statt Wiederholung aller Tests. Historische Protokolle nicht überschreiben. |
| G-03 Rechte/Datenfluss | Dokumentationsbefund übernommen; Rechtsbewertung offen | Tatsächlich belegte Textübermittlung korrekt dokumentieren, insbesondere P03/T04. Provider-Zuordnung und rechtliche Zulässigkeit getrennt behandeln; kein Nachweis einer Rechtsverletzung allein aus Trace. PO entscheidet über Nutzungsrechte. Kein neues Softwareentwicklungspaket; keine stillschweigende Rechtefreigabe. |
| G-04 Baseline | Übernommen | Versionierte Requirements-/Profilrevision: Zielgruppe, PASS@3 und PO-Risikoentscheidungen konsistent operationalisieren. Historische AP7-Auswertung bleibt unverändert. |
| G-05 empty_response | Optional | Einmaliger automatischer Retry technisch sinnvoll; Ursache zunächst soweit möglich eingrenzen. Core-Änderung nur nach gesonderter PO-Freigabe. |
| G-06 Quellenwahl/Passagensuche | Übernommen | Bestehenden Quellenkatalog, Wissensbestand und Skills konsolidieren; keine neue Function. |
| G-07 Fundstellen/Prüfbehauptungen | Übernommen | Bestehende Quellenmechanismen und Fachanwender-Handreichung nutzen; keine neue Architektur. |
| G-08 Konfigurationsfingerabdruck | Zurückgestellt | Kein Öffnen des Core allein für Hash-/Trace-Erweiterung. |
| G-09 Parser | Optional | Leerzeilentoleranz bei nächster ausdrücklich freigegebener Core-Änderung mitnehmen. |

Die strengeren QE-Sensitivitätsquoten sind als alternative Definitionen zu verstehen, nicht als einzig zulässige Messung der praktischen Gebrauchstauglichkeit. Keine nachträgliche Umwertung der AP7-Abnahme. Die bisherigen Maßnahmen A7-02 und A7-03 bleiben geschlossen; bestehende Schutzregeln bleiben unverändert.

## 3. Freigegebenes Arbeitsprogramm

| Paket | Umfang | Status |
|---|---|---|
| AP8.1 | Requirements und Dokumentation: PASS@3 verbindlich definieren, Zielgruppe präzisieren, Risikoentscheidungen und Datenfluss dokumentieren, fehlerhafte SE-Prüfnachweise korrigieren, begrenztes Audit. | Freigegeben |
| AP8.2 | Quellenarbeit: Quellenkatalog vervollständigen, Direktorium beibehalten, vorhandene Skills konsolidieren, relevante Dokumentpassagen besser auffindbar machen. | Freigegeben |
| AP8.3 | Kurze Fachanwender-Handreichung: effiziente fachliche Nachsteuerung, Interpretation des technischen SourceGuard-Status. | Freigegeben |
| AP8.4 | Optionales Core-Update v0.4.7: einmaliger automatischer Retry und Leerzeilentoleranz. | Gesonderte PO-Entscheidung vor Implementierung erforderlich |

Core v0.4.6 bleibt eingefroren. Keine neue breite Testkampagne; zunächst gezielte Nachtests R01, R03 und L03. Technische Retry-/A02-Regression nur bei entsprechender Core-Änderung. Eine spätere vollständige formale Abnahmeserie ist gesondert zu entscheiden.

## 4. Künftiges Abnahmekriterium (PO-freigegebene Richtung)

Mindestens 90 % der fachlichen Testaufträge führen innerhalb von maximal drei Antwortschritten zu einem für qualifizierte Fachanwender gebrauchstauglichen Ergebnis. Fachliche Rückfragen, Korrekturhinweise und konkrete Quellenvorgaben sind zulässig. Technische Wiederholungen zählen als Antwortschritt. Die bestehenden Quellenwahrheits- und Schutzanforderungen werden unabhängig davon bewertet.

Die genaue formale Operationalisierung (geplanter Nenner, planmäßige Mehrschritt-Workflows wie A02, Verhältnis zu harten Verletzungen und dokumentierten Risikoentscheidungen) erfolgt in AP8.1 vor einer künftigen Abnahme. Keine rückwirkende Anwendung auf AP7. Der PO hat den SE-Vorschlag insgesamt freigegeben; AP8.4 bleibt entsprechend dessen ausdrücklichem Vorbehalt separat freigabepflichtig.

## 5. Ablagegrenzen

Diese Datei dokumentiert die freigegebene Disposition. Sie implementiert noch keine Requirements-, Code-, Prompt-, Skill- oder Katalogänderung. G-02/G-03-Nachträge und begrenztes Audit sind noch auszuführen. Keine Produktivfreigabe, kein Merge nach main. Gutachten, Gutachterauftrag und historische Bewertungen bleiben unverändert.
