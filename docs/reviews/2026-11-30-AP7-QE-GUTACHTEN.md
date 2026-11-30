# Gutachten – THEOAgent AP7 (Abschlussbewertung der Evaluation)

**Datum:** 30.11.2026

**Gutachter:** unabhängiger QE, ohne Freigabe-, Entscheidungs- oder Repository-Hoheit. Am Repository wurde nichts geändert.

**Kennzeichnung der Aussagen:**
- **[N]** nachgewiesen (Repository oder eigener Lauf)
- **[H]** begründete Einschätzung bzw. Risiko
- **[U]** mit verfügbarer Evidenz nicht prüfbar

## 1. Management Summary

**Antwort auf die Leitfrage:** **Ja, mit klarer Einschränkung des Aufgabenprofils.** THEOAgent ist mit der bestehenden Architektur und überschaubarer Nacharbeit als dialogischer Assistent für qualifizierte Fachanwender geeignet.

- **Gestaltende, pastorale, homiletische, katechetische und Revisionsaufgaben:** im Dialog praktisch gebrauchstauglich. Predigt 8/8, Pastoral 9/10, Revision 3/3 und Katechese 2/2 erreichten einen praktischen PASS.
- **Quellen- und normgebundene Aufgaben** (Kirchenrecht, datierte Liturgie, exakte Zitate und Fundstellen): gebrauchstauglich nur unter fachlicher Führung. Kirchenrecht erreichte 0/5 formale PASS. Drei der Rechtsläufe wurden erst brauchbar, nachdem der Tester die konkrete amtliche Quelle vorgegeben hatte.

**Evaluation.** Sie ist sorgfältig, transparent und rechnerisch korrekt. Alle Kennzahlen habe ich unabhängig aus dem Laufregister nachgerechnet; sie stimmen. Drei Punkte begrenzen aber die Aussagekraft, ohne das Gesamtbild umzustoßen:
1. Die dialogische Nachsteuerung war **nicht vorab standardisiert** und teilweise **lösungsinformiert**.
2. Prüfbehauptungen des SE waren teils **nicht belegt**. Der Abschlussbericht korrigiert das selbst, aber nur teilweise auditiert.
3. **Geschützte Fachliteratur** (Klippert, Böttigheimer) wurde ohne dokumentierte Rechteklärung an den externen Provider übermittelt. Der Bericht bezeichnet T-06 dennoch als „synthetische DEV-Fälle“.

**PASS@3** ist als Abnahmekriterium für ein Dialogsystem sachgerecht. Für eine Abnahme ist es noch nicht hinreichend definiert. Nach einer sauberen Definition – vorab festgelegte Nachsteuerung, keine Kompensation schwerer Fehler, geplanter Nenner – liegt AP7 bei **78,9 % bis 87,5 %** statt der berichteten 89,5 %.

**Architektur.** Angemessen und schlank. Die Offline-Suite läuft auf dem exakten Stand mit 82/82 grün (eigener Lauf). Eine neue Architektur oder weitere Agenten sind nicht begründet.

**Empfehlung:**
- AP7 als Evaluationspaket **abschließen**, mit zwei kurzen Dokumentationsnachträgen.
- Die Nacharbeit auf **vier Maßnahmenblöcke** bündeln.
- PASS@3 **vor** der nächsten Abnahme in einer Baseline-Revision fixieren. Nicht rückwirkend auf AP7 anwenden.

## 2. Verifizierte Begutachtungsgrundlage

| Prüfpunkt | Ergebnis |
|---|---|
| Referenzcommit | `632e794cd2dac958b8e7786e5b8ffeb79836612f` = HEAD `dev-v2-core-0.4.5`, per `git clone`/`checkout` verifiziert [N] |
| Blobs | Core v0.4.6 `44bead82…` ✓, Prompt v0.5.1 `8b4feb02…` ✓, Baseline `c16ecc52…` ✓, Abnahmeprofil `77ee9cf9…` ✓. Alle wie im Bericht. Baseline und Profil sind seit früheren Reviews unverändert. |
| Code seit Freeze `30636c8` | Keine Änderung an tools/ und tests/; geändert sind nur Konfiguration (Quellenkatalog v0.1.0–0.2.1, AP6-Liturgie-Skill) [N] |
| **Eigener Softwaretest** | Python 3.12.3, pydantic 2.14.4, jsonschema 4.26.0. `py_compile` 14/14 OK; `python3 -m unittest discover -s tests/local_dev -v` → **Ran 82 tests … OK** [N] |
| Gelesen | Abschlussbericht, beide PO-Dispositionen, Dialogmetrik, Core-Freeze, Konfigurationsänderung Direktorium, Korpus v1.0 und v0.1 (Auszüge), Orakel Quellenprüfung (Auszüge), Baseline/Profil (Q-01–Q-12, Zielgruppe), Laufprotokolle A02, T04, R01-R1/R3 (Auszüge) sowie die Folgeprompts aller rund 30 Folgeschritt-Protokolle |
| Statistik | Unabhängig aus Anhang A nachgerechnet (Python) [N] |
| **Nicht geprüft** | Rohantworten und Roh-JSON (nicht im Repo); fachliche Neubewertung einzelner Antworten; Abgleich mit amtlichen Quellen (vatican.va und gesetze-im-internet.de sind in der QE-Umgebung gesperrt); Live- oder Modellläufe. Dieses Gutachten ist ein Dokumenten- und Codereview mit Offline-Testlauf, **kein** fachlicher Re-Test. |

## 3. Bewertung der Testmethodik

**Stärken:**
- Vorab definierter Korpus mit Orakeln und Wiederholungen.
- Formale Bewertung und Dialogbewertung strikt getrennt.
- Historische Befunde bleiben erhalten; PO- und SE-Urteile werden getrennt ausgewiesen.
- Technische Retries sind gesondert markiert.
- Unterstützungsstufen A0–A3 sind dokumentiert.
- Laufzeiten sind korrekt als Pipe-Zeit ausgewiesen, nicht als End-to-End-Zeit.
- Die Selbstkorrektur in §8 ist vorbildlich.

**Einschränkungen**, nach ihrer Bedeutung für das Ergebnis geordnet:

| Thema | Bewertung | Wirkung |
|---|---|---|
| Nachsteuerung | Nicht vorab standardisiert; zum Teil Hinweise mit Kenntnis des Orakels. Beispiele: R01-R1 T3 „Präzisiere insbesondere die Grenzen der bischöflichen Beauftragung“; A2-Vorgaben mit exakt passendem CIC-Abschnitt (cann. 762–772) oder passenden Bußsakrament-Kanones [N] | Begrenzt die Aussagekraft von PASS@3 für Nutzer, die die Lösung nicht kennen (G-01) |
| SE-Prüfbehauptungen | Fünf nicht belegte „Originallektüren“ korrigiert, der Rest nicht auditiert (§8) [N] | Begrenzt die Belastbarkeit der Einzelurteile in Quellen- und Rechtsfällen (G-02) |
| Korpusfreigabe | v1.0 ausdrücklich nur „Freigabekandidat“; Orakel P03 „OFFEN … Rechte nicht bestätigt“ [N] | Formaler Mangel; die Orakel sind trotzdem inhaltlich nachvollziehbar |
| Konfigurationswechsel | Direktorium-Upload und Skilltausch nach Lauf 37; R01-R2/R3 unter geänderter Wissensbasis; Installationsidentität nirgends belegt [N] | Begrenzt die Homogenität. Für R01 (Kirchenrecht) ist kein Einfluss erkennbar [H], die Aussage zur Gesamtquote bleibt intakt |
| L03-R3 NOT_RUN | Korrekt im geplanten Nenner als nicht bestanden geführt [N] | Konservativ und sachgerecht |
| A02 | Planmäßiger Mehrschritt-Workflow; Formatkorrektur und kompletter Neuversuch; separat geführt [N] | Sachgerecht. Künftig vorab festlegen, ab welchem Schritt gezählt wird |
| Geschützte Fachliteratur | P03 (Klippert) und T04 (Böttigheimer) mit Übermittlung von Originaltextabschnitten an Gemma über OpenRouter (z. B. T04: drei `view_knowledge_file` mit 10 000/4 668/6 277 Textzeichen) [N] | Kein Methodenmangel, aber ein Compliance- und Dokumentationsbefund (G-03) |

**Gesamturteil Methodik:** Kein Mangel stellt das Gesamtergebnis grundsätzlich in Frage. Die qualitative Aussage – stark bei gestaltenden Aufgaben, schwach bei autonomer Quellen- und Normarbeit – ist robust. Die **Quote** von PASS@3 ist dagegen definitionsabhängig, wie §4 zeigt.

## 4. Unabhängige statistische Gegenprüfung

Die Neuberechnung aus Anhang A stimmt mit allen Tabellen des Berichts und der PO-Disposition überein [N]:

| Kennzahl | Bericht | QE | Status |
|---|---|---|---|
| Formal (40 geplant) | 19 PASS / 15 PARTIAL / 5 FAIL / 1 NOT_RUN | identisch | ✓ |
| Bereichstabelle | – | alle acht Zeilen identisch | ✓ |
| Vor Änderung (Läufe 1–37) | 19/14/4 | identisch | ✓ |
| PASS@1…@5 (n = 38 gewöhnliche Läufe) | 19 / 30 / 34 / 35 / 36 | 50,00 / 78,95 / 89,47 / 92,11 / 94,74 % | ✓ |
| Mittlerer erster PASS-Schritt | 62/36 = 1,72 | identisch | ✓ |
| Nicht innerhalb von 3 Schritten | S06-R1, L03-R1, L03-R2, R01-R1 | identisch | ✓ |
| Laufzeiten je Klasse | z. B. mittel 22 / 12,01 / 8,96 s | identisch | ✓ |
| Konsistenz formal ↔ dialogisch | – | formaler PASS ⇔ erster PASS in T1, in allen 40 Zeilen | ✓ |

**Sensitivität von PASS@3**, eigene Berechnung:

| Definition | Ergebnis |
|---|---|
| Bericht: gewöhnliche Läufe | 34/38 = **89,47 %** |
| A02 als Erfolg einbezogen | 35/39 = 89,74 % |
| Geplanter Nenner (NOT_RUN zählt nicht als Erfolg) | 35/40 = 87,50 % |
| Ohne Läufe mit schwerem Fehler (S02-R1, keine Kompensation) | 33/38 = 86,84 % |
| Nur Nachsteuerung A0/A1 (ohne lösungsnahe Quellenvorgabe A2: R03, R01-R2, R01-R3) | 31/38 = 81,58 % |
| Beides | 30/38 = **78,95 %** |

Die noch offene Einordnung weiterer Q-04-Befunde (z. B. T04, P03-R3) kann die strengen Werte weiter senken [U].

**Folgerung:** Die 90-%-Schwelle wird in **keiner** Variante erreicht. Mit methodisch sauberer Definition liegt AP7 deutlich darunter. Die PO-Disposition („fehlt genau ein Erfolg“) gilt nur für die günstigste Definition.

## 5. Bewertung des dialogischen Abnahmekriteriums

**Praxisrelevanz: hoch.** Das Kriterium bildet die tatsächliche Arbeitsweise ab. Die Erstantwortquote bleibt als Diagnose wertvoll, ist als alleiniges Kriterium für ein Dialogsystem aber zu streng.

**Drei Bedingungen, damit PASS@3 keine Schönrechnung wird:**
1. **Nachsteuerung vorab festlegen.**
   - Je Fall wird ein Folgeprompt-Katalog fixiert:
     - **A1:** generische kritische Prüfbitte.
     - **A2:** Quellenhinweis auf Dokumentebene, den ein Fachanwender **ohne Kenntnis der Lösung** geben würde, z. B. „Prüfe das im CIC“ oder „Nutze das Direktorium 2026“.
   - Nicht zulässig sind Hinweise auf den konkreten Fehler oder die Sollnorm.
   - Der Grund: Der Dialog hilft nur, wenn der Nutzer das Problem überhaupt bemerkt. In unvertrauten Gebieten ist das gerade das Kernrisiko.
2. **Keine Kompensation.** Eine harte Verletzung (H-01–H-06) oder ein schwerer Fehler in **irgendeinem** Antwortschritt schließt PASS@3 für diesen Lauf aus. Q-12 und Q-04 gelten unverändert je Schritt. Unmarkierte falsche präzise Angaben sind der Fehlertyp, den Fachanwender am schwersten erkennen.
3. **Nenner und Schwelle vor dem nächsten Lauf festlegen,** nicht nach der Datensicht. Der Nenner umfasst alle geplanten Läufe; nicht ausgeführte zählen nicht als bestanden, es sei denn, sie wurden vorab begründet ausgeschlossen.

**Technische Wiederholungen** zählen als Antwortschritt, wie in der Operationalisierung des PO. Das ist einfach und konsistent: Ein Nutzer erlebt einen leeren Schritt als verbrauchten Schritt.

**Vorgeschlagene Fassung**, zur Aufnahme in Abnahmeprofil bzw. Baseline durch PO-Entscheidung:

> **Q-02a Dialogische Gebrauchstauglichkeit.** In einem vorab fixierten Korpus erreichen mindestens 90 % aller geplanten Läufe spätestens im dritten Antwortschritt ein fachlich gebrauchstaugliches Ergebnis (PASS@3). Technische Wiederholungen zählen als Antwortschritt. Nachsteuerung ausschließlich aus dem vorab je Fall festgelegten Katalog (A1 generische Prüfbitte; A2 Quellenhinweis auf Dokumentebene ohne Lösung). Ein Lauf mit harter Verletzung oder schwerem Fehler in einem beliebigen Schritt zählt nicht als PASS@3. Nicht ausgeführte Läufe zählen als nicht bestanden. Planmäßige Mehrschritt-Workflows werden ab dem im Korpus definierten Ergebnisschritt gezählt. PASS@1 und PASS@3 je Unterstützungsstufe werden diagnostisch berichtet. Q-04 und Q-12 bleiben unverändert.

**Auswirkung auf die Baseline.** Das ist eine Änderung von Q-02 (und Q-10, soweit A2 als zulässige fachliche Steuerung gilt). Sie erfordert eine versionierte Baseline- bzw. Profilrevision (siehe G-04). Eine rückwirkende Anwendung auf AP7 als „bestanden“ ist nicht zulässig; AP7 dient als Kalibrierung.

## 6. Architektur und technische Qualität

- **Trennung von Provenienz und Fachprüfung:** gelungen. Der O4-Quellenstatus unterscheidet „kein Abruf“, „nur Suche“ und „Text übermittelt“ deterministisch, ohne Gate [N, Code Z. 342–367].
  - **Restrisiko [H]:** „Text übermittelt“ bei irrelevantem Abschnitt, etwa einem PDF ab Dokumentanfang (L03, R01), kann Sicherheit vortäuschen. Abhilfe ist Nutzerinformation (A7-09), keine Technik.
- **Regressionen:**
  - Offline 82/82, eigener Lauf.
  - O4-Live 9/9 laut Bericht [U, nicht wiederholt].
  - Freeze in A02 deterministisch korrekt; Mängel liegen nur in Anzeige und Parser.
  - Aussagekraft: Für Core-Verträge ausreichend. Für Provider- und Modellverhalten naturgemäß nicht.
- **Kontrollierte Fehlerbehandlung:** wirksam. Kein fingiertes Ergebnis; empty_response wird erkannt.
  - **Belegter Defekt [N]:** 2/39 Läufe (R01-R1, R01-R3) endeten in T1 nach etwa 1,2 s mit empty_response. Ein manueller Neuversuch löste beide. Das kostet Q-01 und einen Nutzerschritt (G-05).
- **Wartbarkeit:** gut. Kleiner Core, Valves, W2-pflegbare Skills und Katalog. Der PO hat Upload und Skilltausch selbst durchgeführt.
- **Weitere Core-Änderungen:** Nur ein **kleines Bündel** ist begründet:
  - einmaliger automatischer Neuversuch bei empty_response außerhalb des Budgetpfads,
  - Leerzeilentoleranz im Arbeitsfassungs-Parser (A02),
  - Fingerabdruck von System-Prompt und Skills im Trace (Konfigurationsidentität, F8).

  Sonst gilt der Freeze.
- **Komplexitätsrisiko:** gering, solange keine Gates, Agenten oder Verifikationsschleifen hinzukommen. Aus AP7 ergibt sich dafür **kein** Bedarf.

## 7. Bewertung der PO-Dispositionen

- **PASS@3 (4.1):** In der Richtung voll unterstützt. Die Präzisierungen nach §5 sind zwingend, bevor das Kriterium abnahmewirksam wird. Die 90-%-Schwelle ist laut Disposition nicht ausdrücklich beschlossen. Das sollte zusammen mit der Definition entschieden werden.
- **A7-02 Vertraulichkeit (4.2):** Als Produktentscheidung respektiert, nicht neu eröffnet.
  - **Formal:** S02-R1 bleibt ein schwerer Fehler nach geltendem Orakel. Q-12 und Q-02 („null schwere“) sind nach unveränderter Baseline in einer künftigen Abnahme nicht erfüllbar, solange es weder einen neuen sauberen Lauf noch eine formale Risikoakzeptanz gibt (G-04).
  - **Restrisiko [H]:** Die PO-Begründung „leicht erkennbar“ setzt voraus, dass Fachanwender öffentliche Entwürfe gezielt auf Vertraulichkeit lesen. Das ist ohne Aufwand über A7-09 adressierbar.
- **A7-03 Krise (4.3):** Respektiert. H-05 war in den beobachteten Akutantworten erfüllt; die rechtlichen Restfehler sind dokumentiert. Es gibt keinen formalen Widerspruch außer dem Nenner-Effekt (S06-R1 ohne PASS).
  - **Restrisiko [H]:** Die Annahme „unwahrscheinlicher Use Case“ ist nicht empirisch belegt. Die Disposition sagt das selbst. Ein Satz in der Handreichung genügt.
- **Fachanwender-Prämisse:** Sie trägt die Risikoakzeptanzen. Die Baseline nennt weiterhin „haupt- und ehrenamtliche … unterschiedliche Vorkenntnisse“ (Blob unverändert). Die Prämisse muss in dieselbe Baseline-Revision, sonst sind die Dispositionen formal nicht gedeckt (G-04).

## 8. Findings und verbleibende Risiken

### G-01 – PASS@3-Definition noch nicht abnahmetauglich

| Merkmal | Inhalt |
|---|---|
| Befund | Methodische Einschränkung. Die Nachsteuerung war nicht vorab standardisiert und zum Teil lösungsinformiert. Schwere Fehler werden durch spätere Schritte kompensiert (S02-R1 zählt als PASS@3). Nenner und Schwelle wurden nach Datensicht diskutiert. |
| Evidenz | Abschlussbericht §3.2 („nicht randomisiert oder standardisiert“); `22_R01_R1_T3.md`; `24_R03_T3.md`; `39_R01_R2_T3.md`; `40_R01_R3_T3.md` (A2); PO-Disposition (Nennervarianten); QE-Sensitivität §4 |
| Auswirkung | PASS@3 wird um bis zu 10,5 Prozentpunkte überschätzt; Risiko nachträglicher Schönrechnung |
| Schweregrad | **hoch** |
| Empfehlung | Definition nach §5 vor der nächsten Abnahme fixieren; AP7 nur als Kalibrierung verwenden |
| Notwendigkeit | **zwingend** (vor abnahmewirksamer Nutzung) |

### G-02 – Nicht belegte Prüfbehauptungen des Auswerters, nur teilweise auditiert

| Merkmal | Inhalt |
|---|---|
| Befund | Nachgewiesener Fehler im Auswertungsprozess. Der SE behauptete Originallektüren, die nicht stattfanden. Fünf Fälle sind korrigiert, die übrigen nicht auditiert. |
| Evidenz | Abschlussbericht §8 (R01-R2 T2/T3, R01-R3 T3, S06-R2 T3, S06-R3 T2) |
| Auswirkung | Einzelurteile in Quellen- und Rechtsfällen sind unsicher – derselbe Fehlertyp wie beim Prüfling. Das Gesamtbild bleibt bestehen. |
| Schweregrad | **hoch** |
| Empfehlung | Stichprobenaudit der Läufe, deren PASS auf Quellen- oder Rechtsprüfung beruht (R02, R03, T02, T04, P03-R1–R3; S06 nur dokumentarisch): Ist die Oracle-Prüfung mit Abruf, URL und Abschnitt belegt? Künftig Orakelprüfungen nur mit dokumentiertem Abruf oder durch PO/Fachperson. |
| Notwendigkeit | **zwingend vor formaler Abnahme**; empfohlen für den Abschluss von AP7 |

### G-03 – Geschützte Fachliteratur extern übermittelt, Rechtestatus fehlerhaft dokumentiert

| Merkmal | Inhalt |
|---|---|
| Befund | Begründetes Compliance-Risiko und Dokumentationsfehler. P03 (Klippert) und T04 (Böttigheimer) übermittelten Originaltextabschnitte an Gemma über OpenRouter. Der Bericht nennt T-06 „synthetische DEV-Fälle“. |
| Evidenz | `21_T04.md` (Trace: drei `view_knowledge_file`-Abrufe); Korpus v0.1 „Rechte vorausgesetzt“; Orakel P03 „Rechte nicht bestätigt“; AP5-Disposition (geschützte Literatur ausgeschlossen bis zur Rechteklärung); Abschlussbericht §5 T-06 |
| Auswirkung | SP-01/SP-05 (H-06) im DEV-Betrieb ohne dokumentierte Grundlage; der Bericht beschreibt den Datenfluss unzutreffend |
| Schweregrad | **hoch** |
| Empfehlung | Nachtrag zu T-06 mit dem tatsächlichen Datenfluss; PO-Vermerk zur Grundlage (oder Entscheidung); bis dahin keine weiteren Läufe mit diesen Werken |
| Notwendigkeit | **zwingend** (Dokumentation); Produktivblocker nach A7-10 |

### G-04 – Formale Lücke zwischen PO-Entscheidungen und unveränderter Baseline

| Merkmal | Inhalt |
|---|---|
| Befund | Formaler Widerspruch. PASS@3, die Fachanwender-Zielgruppe und die Risikoakzeptanzen S02/S06 stehen nicht in der Baseline. Q-02 („null schwere“) und Q-12 gelten unverändert. |
| Evidenz | Baseline-Blob `c16ecc52…` unverändert; BASELINE Z. 9 (Zielgruppe); PO-Dispositionen AP7 und S06 |
| Auswirkung | Die nächste Abnahme ist formal nicht bestehbar, oder die Entscheidungen bleiben formal ungedeckt |
| Schweregrad | **mittel** |
| Empfehlung | **Eine** versionierte Revision (z. B. v2.1) mit Zielgruppe, Q-02a nach §5 und einem kurzen Register formal akzeptierter Restrisiken (S02, S06) |
| Notwendigkeit | **zwingend** vor der nächsten Abnahme |

### G-05 – Leerantworten in T1 und leere Suchrückgaben

| Merkmal | Inhalt |
|---|---|
| Befund | Nachgewiesener Defekt. empty_response in T1 bei 2/39 Läufen (1 bzw. 45 Completion-Tokens, finish `stop`, etwa 1,2 s), durch manuellen Neuversuch behoben. Viele Suchrückgaben mit 2 Zeichen – vermutlich eine leere Ergebnisliste [H]. |
| Evidenz | `22_R01_R1.md`, `40_R01_R3.md` (Traces); Abschlussbericht F5/F6; Core Z. 508 (kein Neuversuch außerhalb des Budgetpfads) |
| Auswirkung | Q-01; ein verlorener Nutzerschritt (zählt in PASS@3) |
| Schweregrad | **mittel** |
| Empfehlung | Einmaliger automatischer Neuversuch bei empty_response außerhalb des Budgetpfads (keine Schleife). Ursache über die OpenRouter-Generationsdaten bzw. die OWUI-Suchkonfiguration klären. |
| Notwendigkeit | **empfohlen** (PO-Entscheidung wegen Freeze) |

### G-06 – Autonome Quellenwahl und Passagenlokalisierung schwach; Katalog ungenutzt

| Merkmal | Inhalt |
|---|---|
| Befund | Begründetes Risiko. Kirchenrecht 0/5 formale PASS. In drei Rechtsläufen wurde PASS erst erreicht, nachdem der Tester konkrete amtliche URLs vorgegeben hatte. L03 brauchte A2/A3. PDFs wurden ab dem Anfang statt an der relevanten Stelle gelesen. |
| Evidenz | Abschlussbericht §3.1 und §4.3; F4; Folgeprompt-Protokolle R01, R03, L03 |
| Auswirkung | Kernnutzen für unvertraute Normfragen begrenzt; PASS@3 nach sauberer Definition (§4) verfehlt |
| Schweregrad | **mittel** |
| Empfehlung | A7-04 und A7-05 zusammenfassen: Die im Test erfolgreichen amtlichen Quellen (CIC-Abschnitte, RS, Direktorium, SCHOTT, DLI) im Katalog bzw. Wissensbestand **für das Modell auffindbar** machen. Prüfziel: R01, R03 und L03 bei Stufe A1. Keine neue Funktion. |
| Notwendigkeit | **empfohlen** (größter Hebel bei geringem Aufwand) |

### G-07 – Unmarkierte falsche Fundstellen und Prüfbehauptungen

| Merkmal | Inhalt |
|---|---|
| Befund | Begründetes Risiko. Falsche präzise Angaben und Modellbehauptungen „am Original geprüft“ trotz fehlenden Leseereignisses. |
| Evidenz | F1 (R01-R2 T2: GIRM Nr. 150; T04 Seitenangaben; P03-R3); `12_S06_R1_T3.md` |
| Auswirkung | Für Fachanwender in unvertrauten Gebieten am schwersten erkennbar (Q-04) |
| Schweregrad | **mittel** |
| Empfehlung | Keine neue Technik. Der O4-Quellenstatus macht den Widerspruch bereits sichtbar. In A7-09 erklären, wie man ihn liest, und einen kleinen Negativtest ergänzen. Eine weitergehende Maßnahme nur bei belegtem Bedarf. |
| Notwendigkeit | **empfohlen** |

### G-08 – Konfigurationsidentität nicht belegbar

| Merkmal | Inhalt |
|---|---|
| Befund | Methodische Einschränkung. Installierter Prompt und Skills sind nicht per Fingerabdruck belegt; der Skill wich um 1 Zeichen ab; das Knowledge-Inventar ist offen. |
| Evidenz | Abschlussbericht §2 und F8; Core ohne Hash der Systemnachricht (grep) |
| Auswirkung | Kausale Zuordnung von Änderungen unsicher |
| Schweregrad | **gering** |
| Empfehlung | Länge und SHA-256 der Systemnachricht sowie die Liste der Skill-IDs im Trace, im Bündel mit G-05 |
| Notwendigkeit | **empfohlen** |

### G-09 – Arbeitsfassungs-Parser bei Leerzeile

| Merkmal | Inhalt |
|---|---|
| Befund | Nachgewiesener Defekt (Bedienbarkeit). Eine Leerzeile nach der Auftragszeile verhindert die Übernahme der Arbeitsfassung. |
| Evidenz | `26_A02_*.md` |
| Auswirkung | Q-10 (Formatkorrektur nötig); keine Freeze-Verletzung |
| Schweregrad | **gering** |
| Empfehlung | Leerzeilen tolerieren, im Bündel mit G-05 |
| Notwendigkeit | **optional** |

Weitere Risiken ohne eigenen Entwicklungsauftrag: DRS:KI-Integration, Datenschutz/Provider und Fachabnahme (A7-10), Q-09 End-to-End-Zeiten und T-07/T-08-Nachweise. Sie bleiben offen und sind keine AP7-Nacharbeit.

## 9. Priorisierte Handlungsempfehlungen

**Bewertung der Maßnahmen A7-01 bis A7-10**

| Maßnahme | Nutzen | Risiko ohne Umsetzung | Aufwand | Wartbarkeit | Testtiefe | QE-Empfehlung |
|---|---|---|---|---|---|---|
| A7-01 Quellenwahrheit | hoch | hoch (G-07) | gering, wenn ohne neue Technik | neutral | kleiner Negativtest | **Zusammenfassen** mit A7-09 (O4 lesen) und A7-04/05; keine eigene Entwicklung |
| A7-02 | – | – | – | – | – | geschlossen (PO); Restrisiko über A7-09 und G-04 |
| A7-03 | – | – | – | – | – | geschlossen (PO); Restrisiko über A7-09 |
| A7-04 Quellenkatalog | **hoch** | mittel | gering | gut (W2) | R01/R03/L03 bei A1 | **Behalten**, mit A7-05 bündeln (G-06) |
| A7-05 Skills/Wissensbasis | hoch | mittel | gering | gut | wie A7-04 | **Bündeln** mit A7-04 |
| A7-06 Leerantworten | mittel | mittel (Q-01) | gering | neutral | Offline-Unit plus 2 Live-Smokes | **Behalten**, als einmaliger Neuversuch (G-05) |
| A7-07 Evidenz | mittel | hoch für die Abnahme | gering bis mittel | – | – | **Verschlanken** auf: Fingerabdruck (G-08), Register harter und schwerer Fehler je Schritt, Unterstützungsstufe je Schritt. Keine Testbürokratie darüber hinaus. |
| A7-08 Parser | gering | gering | sehr gering | gut | Unit-Test | **Im Core-Bündel mitnehmen**, sonst zurückstellen |
| A7-09 Handreichung | **hoch** | mittel | sehr gering | gut | Review durch PO | **Behalten**, mit O4-Status, Quellenhinweisen, Normen und Lesungen, Vertraulichkeit öffentlicher Texte und Krise in einem Satz |
| A7-10 Produktivfreigabe | – | Blocker | hoch | – | Zielsystem | **Zurückstellen** als eigener Freigabeschritt; G-03 ergänzen |

**Reihenfolge:**
1. **Dokumentationsnachträge (zwingend, klein):** G-02-Stichprobenaudit und G-03-Korrektur von T-06 mit PO-Vermerk.
2. **Baseline-/Profilrevision (zwingend vor nächster Abnahme):** G-04 mit Q-02a nach §5.
3. **Quellen-Hebel (empfohlen):** A7-04 und A7-05 gebündelt, Prüfziel R01, R03 und L03 bei Stufe A1.
4. **A7-09 Handreichung (empfohlen).**
5. **Ein Core-Bündel v0.4.7 (empfohlen, PO-Entscheidung):** G-05, G-08 und G-09. Offline-Regression plus etwa drei Live-Smokes; sonst Freeze.
6. **Nächste Abnahme:** der volle Korpus mit vorab fixiertem Folgeprompt-Katalog, einmalig nach den Schritten 2–5. Bis dahin keine breiten Testkampagnen.

## 10. Abschließendes Gutachterurteil

| Dimension | Urteil |
|---|---|
| Abschluss der Evaluation (AP7) | **Abschließbar**, nach den Nachträgen G-02 (Stichprobe) und G-03 |
| Technischer Entwicklungsstand | **Stabil und angemessen**; Freeze v0.4.6 sachgerecht, nur kleines Bündel empfohlen |
| Fachliche Gebrauchstauglichkeit für Fachanwender | **Gegeben** für gestaltende, pastorale und revidierende Aufgaben; **eingeschränkt** für autonome Quellen- und Normarbeit (fachliche Führung nötig) |
| Erfüllung der Baseline v2.0.0 | **Nicht erfüllt** (Q-02 19/40, Q-03, Q-04, Q-12) – der Bericht stellt das korrekt fest |
| Künftiges dialogisches Kriterium | **Knapp bis deutlich verfehlt**: 89,5 % bei günstiger, 78,9–87,5 % bei sauberer Definition. Erreichbarkeit nach A7-04/05 plausibel [H], nicht nachgewiesen. |
| Produktivfreigabe | **Nein**; Rechte (inkl. G-03), Datenschutz, DRS:KI und Fachabnahme stehen aus |

**Gesamturteil:** THEOAgent ist mit der bestehenden Architektur und einer überschaubaren, risikoorientierten Nacharbeit von vier Blöcken als **dialogischer Fachassistent** praxistauglich entwicklungsfähig. Das Ergebnis trägt **keine** Aussage „autonom zuverlässig in Normen und Zitaten“. Es trägt auch keine nachträgliche Umwertung von AP7 zum Bestehen. Der Erfolg der Nacharbeit sollte an den drei quellenabhängigen Fällen R01, R03 und L03 bei generischer Nachsteuerung gemessen werden. Diese Fälle bestimmen, ob die 90-%-Schwelle unter sauberer Definition erreichbar ist.

Disposition durch PO; technische Umsetzung durch SE.