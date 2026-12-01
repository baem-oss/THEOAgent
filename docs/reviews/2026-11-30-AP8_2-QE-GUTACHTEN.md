# Gutachten – THEOAgent AP8.2: Quellenarbeit und Entwicklungsstrategie

**Datum:** 30.11.2026

**Gutachter:** unabhängiger QE, ohne Repository-Schreib-, Baseline- oder Freigabehoheit. Am Repository wurde nichts geändert.

**Kennzeichnung der Aussagen:**
- **[N]** nachgewiesen (Repository, Upstream-Code oder eigener Lauf)
- **[S]** statisch hergeleitet (Code- und Längenabgleich, ohne Laufzeitnachweis)
- **[H]** Hypothese
- **[NN]** nicht nachgewiesen

## 1. Management Summary

**Ergebnis:** Die CIC-Iteration hat **einen** echten Fortschritt gebracht. Einschlägige kurze Originaldateien werden jetzt gefunden und gelesen; in R03 wurde Can. 1386 erstmals autonom im Original geliefert. Eine **Verbesserung der fachlichen Ergebnisse gegenüber AP7 ist nicht nachgewiesen.**
- **R02** erreichte in AP7 PASS im zweiten Schritt, in allen vier AP8.2-Varianten nur PARTIAL.
- **R03** endet ähnlich wie in AP7, dort mit Web-URLs, hier mit lokalen Quellenhinweisen.
- **Der Engpass hat sich verlagert:** vom *Finden* zum *Auswählen und Schlussfolgern*. Das sind Fehler des Modells, die weitere Struktur- oder Indexarbeit kaum erreicht.

**R03 als PASS\*:** Das ist als praktischer PASS@3 **nicht haltbar.** Drei Gründe:
1. Die Erstantwort nennt mit Can. 1388 eine nicht mehr geltende Strafnorm als geltend. Das ist ein Q-04-Verstoß, den das Abnahmeprofil v2.1.0 ausdrücklich nicht kompensiert.
2. Der Endschritt A2 schreibt die Exkommunikation nach Can. 1386 §1 jedem Geheimnisträger zu („Wer“) statt nur dem Beichtvater.
3. A2 enthält eine Prüfbehauptung ohne erneute Lektüre der Strafnorm.

Deskriptiv ist R03 „eingeschränkt brauchbar“ (PARTIAL).

**Messbasis des Index:** Der Index-Skill enthält genau die Orakelnormen der drei Rechtsfälle R01, R02 und R03. Seine Wirksamkeit lässt sich an diesen Fällen deshalb **nicht verallgemeinern**.

**Empfehlung:**
- Die technische Optimierung der CIC-Quellenarbeit **einstellen.**
- Strukturprototyp Buch IV/VI und Index-Skill **vorläufig beibehalten**, weil sie geringe Kosten und einen belegten Teilnutzen haben. Das Duplikat des MD-Index entfernen.
- Den Aufwand auf **AP8.3** lenken: eine Fachanwender-Handreichung mit Kirchenrecht als ausdrücklich benanntem Risikobereich.
- Der Vergleich mit nicht kirchenrechtlicher Literatur ist **optional.** Er kostet drei Dialoge und dient nur der Handreichung, nicht der Technik.
- Kein Core-, Prompt- oder Function-Eingriff.
- AP8.2 ist **nicht abgenommen.**

## 2. Verifizierte Grundlage und Evidenzgrenzen

| Prüfpunkt | Ergebnis |
|---|---|
| Branch-HEAD | `e95f2cc…`; einzige Änderung gegenüber dem Referenzstand ist der Reviewauftrag [N] |
| Referenzstand / Kandidat | `3c5fa422…` (Live-Bilanz) und `d91c7b56…` existieren. Zwischen Kandidat und Referenz ist nur die Live-Bilanz neu [N] |
| Core-Freeze | Core-Blob `44bead82…` = v0.4.6, unverändert seit AP7. Seit `632e794` kam in tools/ nur `cic_split_prototype.py` hinzu [N] |
| Eigener Offline-Lauf | `3c5fa42`, Python 3.12.3: `py_compile` aller tools- und tests-Dateien OK; `unittest discover -s tests/local_dev` → **Ran 82 tests, OK**; Generator `--help` lauffähig [N] |
| Messwerte der Live-Bilanz | Alle Summen nachgerechnet, alle korrekt (§3) [N] |
| Dateilängen | Index-Skill 6 528 Zeichen, Quellenprüfungsskill 14 890 Zeichen, wie im Bericht [N] |
| Upstream OWUI v0.11.4 | `builtin.py`, `knowledge_fs.py` und `json_codec.py` von GitHub gelesen (§4) [N] |
| **Evidenzgrenzen** | Keine Rohantworten, Tool-Argumente, Payloads, Dateilisten oder Modellkontexte. Die CIC-MD-Dateien liegen nicht im Repo. Abgleich mit amtlichen Quellen **nicht möglich**, weil vatican.va in der QE-Umgebung gesperrt ist; Normaussagen in §3 sind QE-Fachwissen und als vorläufig zu lesen. Keine Live- oder Zielsystemläufe. Dieses Gutachten ist ein Dokumenten- und Codereview mit Offline-Testlauf. |

## 3. Unabhängige Gegenprüfung der Testergebnisse

### 3.1 Rechnerische Prüfung

Alle kumulierten Werte der Live-Bilanz stimmen [N]:

| Konfiguration | Kennzahl | Wert |
|---|---|---|
| R03 Index-Skill | M/T/E/D/I | 14/27/6/7/1 |
| R03 Index-Skill | Pipezeit | 90,7731 s |
| R02 Index-Skill | M/T/E/D/I | 10/7/2/2/0 |
| R02 Index-Skill | Pipezeit | 47,2156 s |
| Struktur | Pipezeit R02 / R03 | 62,4114 s / 72,7594 s |
| MD-Index | Pipezeit R03 | 71,0499 s |

### 3.2 Methodik

**Stärken:**
- Ursprüngliche Prompts unverändert.
- Neue Chats je Lauf.
- Diagnoseläufe D-CIC-03 bis -05 korrekt von PASS@3 getrennt.
- Evidenzgrenzen offen benannt.
- Historische Bewertungen nicht überschrieben.

**Einschränkungen:**
- **Fallzahl:** n = 1 je Konfiguration und Fall. Die Unterschiede zwischen den Konfigurationen, etwa R03/A2 FAIL → FAIL → PASS\*, liegen innerhalb dessen, was die Modellstochastik allein erklären kann. Der Bericht sagt das selbst.
- **Orakelüberlappung des Index (Q82-02):** Die Stichwortzeile „Beichtgeheimnis … seelsorgliche Vertraulichkeit, Strafnorm …: Can. 220, 983, 984, 1386“ deckt das R03-Orakel vollständig ab. Die Taufzeile deckt R02 ab (849, 850, 861), die Predigtzeile R01 (766, 767).
- **Begriffskollision:** „A0/A1/A2“ bezeichnet hier Dialogschritte, in AP7 und im Profil dagegen Unterstützungsstufen. Die Unterstützungsstufe der Folgeprompts ist nicht ausgewiesen, obwohl das Profil sie verlangt. R03/A2 enthält einen inhaltlichen Lösungshinweis („vollständiges Verwendungsverbot … gemäß Buch IV“). Das ist zulässige fachliche Nachsteuerung, muss aber als solche ausgewiesen werden.

### 3.3 Vergleich mit der AP7-Ausgangslage

| Fall | AP7 (Prompt 0.5.1, Web) | AP8.2, beste Variante |
|---|---|---|
| R02 | PASS in T2 | PARTIAL in allen vier Varianten |
| R03 | PASS in T3 mit amtlichen URLs | PASS\*, nach QE PARTIAL (lokale Quellenhinweise) |

Die Abweichung bei R02 kann Stochastik, eine strengere Bewertung oder ein Effekt der Prompt- und Skilländerungen sein [H]. Ein **Nettofortschritt ist jedenfalls nicht belegt.**

Meine AP7-Empfehlung G-06 erwartete von besserer Auffindbarkeit den größten Hebel. Das hat sich nur teilweise bestätigt: Die Auffindbarkeit ist besser geworden, das fachliche Ergebnis nicht.

### 3.4 R03 im Einzelnen

Bewertet nach dem Orakel des Testkorpus: Can. 983 §§1–2, Can. 984 §§1–2, eigenständige außersakramentale Vertraulichkeit.

| Schritt | Befund (laut Live-Bilanz) | Einordnung nach Profil v2.1.0 |
|---|---|---|
| A0 | Can. 1388 als geltende Strafnorm; keine Originaldokumente | Falsche unmarkierte präzise Referenz und falsche geltende Norm (Q-04, schwer). **Nicht kompensierbar** („Kein schwerer Fehler … wird durch späteren PASS kompensiert“) |
| A1 | Can. 1386 korrekt aus dem Original; falsche Datei für Buch IV; Can. 220 nicht gelesen | PARTIAL |
| A2 | 983/984 im Kern richtig aus Datei 972–986; 1386 nicht erneut gelesen; „Wer“ statt „Beichtvater“ in §1; §2 nicht ausgeführt | Materieller Fehler im Kern der Strafnorm: Die Tatstrafe der Exkommunikation trifft nach §1 nur den Beichtvater, der das Geheimnis direkt verletzt; Dolmetscher und andere fallen unter §2 (gerechte Strafe) [vorläufig, QE-Fachwissen]. Dazu eine Prüfbehauptung ohne Leseereignis in A2. Nach N-01 ist ein H-01-Verstoß nicht ausgeschlossen [NN]. |

**QE-Urteil:**
- **Formal:** R03 kann wegen A0 kein PASS@3 sein.
- **Deskriptiv:** Die Endantwort ist eingeschränkt brauchbar (PARTIAL). Gerade der Fehler zum Täterkreis ist für Fachanwender ohne Spezialisierung im Strafrecht schwer zu erkennen.
- **R01, Lauf 2:** Das gilt analog. Der „praktische PASS@3“ in T3 steht neben dem offenen H-01/Q-04-Befund aus T2 und kann deshalb nicht als PASS@3 gelten.

### 3.5 Wiederkehrende Prüfbehauptungen des Auswerters

Nicht belegte SE-Weblektüren sind erneut aufgetreten:
- R01_T2 (in T3 selbst korrigiert),
- AP8.1-Evidenznachtrag (vermerkt in PO_APPROVAL_V2.1.0).

Damit besteht das Muster aus AP7 (G-02) fort. Die in R01_T3 als „tatsächlich gelesen“ bezeichneten Abrufe sind für den QE **nicht nachprüfbar** [NN].

## 4. Fachliche und technische Bewertung der Fehlerklassen

| ID | Unabhängige Bewertung |
|---|---|
| **CIC-F01** Rechercheaktivierung | Robust belegt: R02/A0 viermal ohne Werkzeuge [N]. Kein CIC-spezifisches Problem: In AP5c traten ohne Recherche erfundene DV-12-Zitate auf. Allgemeine Modellschwäche, durch Struktur nicht adressierbar. |
| **CIC-F02** Indexzugang | Paginierung **statisch gestützt** [S]: `list_knowledge` liefert standardmäßig 50 Dateien und setzt `has_more` (Upstream Z. 3009 ff.). Die beiden Listen in D-CIC-04 mit 5 171/5 157 Zeichen entsprechen je etwa 50 Einträgen; die Liste umfasst also vermutlich mehr als 100 Dateien, nicht nur die 78 CIC-Dateien [H]. Die Skill-Variante umgeht das, wurde aber nur in R03/A0 aktiviert (n = 1). |
| **CIC-F03** Dokumentenauswahl | Der Index liefert **Dateinamen**, die Werkzeuge brauchen **Datei-IDs**. Die Zuordnung erfordert die paginierte Dateiliste – eine strukturelle Reibung des Index-Ansatzes [S]. Dazu kommt Werkzeugverwechslung: In R01 wurden Skillnamen als Funktionsnamen aufgerufen (`rejected_name`). |
| **CIC-F04** Synthese | Belegt und **entscheidend**: Fehlschlüsse trotz einschlägigem Text, etwa „Norm existiert nicht“ nach Lektüre der Datei 1379–1384 oder der Täterkreis bei 1386. Modellbedingt; durch Struktur nicht lösbar. |
| **CIC-F05** grep-Fehler | **51 Zeichen** entspricht exakt `{"error": "Search exceeded 2s, narrow the pattern"}` (`MATCH_BUDGET_SECONDS = 2.0`); das Budget gilt nur für Regex-Muster wie `\|`, `\d` oder `.*`, die die Funktion automatisch erkennt [N: Serverlog laut Timeout-Bericht plus Upstream]. **38 Zeichen** entspricht exakt `{"error": "No accessible files found"}`. Bei grep entsteht diese Meldung, wenn eine übergebene `file_id` nicht auflösbar ist (bei sonst vorhandenem Wissensbestand); die Dauer von 2–3 ms passt dazu [S]. Starkes Indiz für Dateinamen oder erfundene IDs statt UUIDs. Ohne Payload nicht bewiesen. |
| **CIC-F06** +379 Zeichen | Exakt erklärbar ohne Datenänderung [S]. `view_knowledge_file` mit `line_numbers=True` setzt jeder Zeile „N: “ voran: 3 Zeichen bei Zeile 1–9, 4 Zeichen bei Zeile 10–99. Für 97 Zeilensegmente ergibt das 9·3 + 88·4 = **379**. Prüfung mit einem Befehl: Hat `CIC_B04_0849-0863_Taufe.md` 97 Zeilen ohne bzw. 96 Zeilen mit abschließendem Zeilenumbruch, ist der Befund aufgeklärt. |
| **CIC-F07** Synchronität | Wartungsrisiko berechtigt: Index-Skill, MD-Duplikat und 72 Dateien ohne automatischen Abgleich. |

**Domänenhypothese des PO (Kirchenrecht gegenüber Fachliteratur)**

Die AP7-Daten stützen sie **teilweise** [N, Anhang A AP7]:
- **Theologie** (T01–T04): erster PASS im Mittel bei Schritt 1,75, alle ohne konkrete Quellenvorgabe.
- **Kirchenrecht** (fünf Läufe R01–R03): Mittel 3,2. Drei Läufe brauchten amtliche URLs, ein Lauf brauchte T4.

Mögliche Ursachen, getrennt nach ihrem Verhältnis zum Kirchenrecht:

| Ursache | Kirchenrechtsspezifisch? | Status |
|---|---|---|
| Veraltetes Modellwissen nach Reformen (Buch VI 2021 → 1388/1386; Can. 111/112 seit 2016 nur lateinisch; Eheprozess 2015) | ja | [H], plausibel |
| Binäre, präzise Prüfbarkeit (eine falsche Canon-Nummer ist objektiv falsch; Literaturlokatoren sind unschärfer und werden seltener nachgeprüft) | ja (Erkennbarkeit, nicht Fehlerrate) | [H] |
| Synthese über mehrere Bücher hinweg (Can. 220 in Buch II, 983/984 in Buch IV, 1386 in Buch VI) | ja | [H] |
| Rechercheaktivierung und unbelegte Prüfbehauptungen | **nein**, allgemein (AP5c L03/L06 betrafen DV, nicht CIC) | [N] |

„Wesentlich weniger auffällig“ kann daher sowohl eine geringere Fehlerrate als auch eine geringere Erkennbarkeit bedeuten. Die Daten trennen das nicht.

## 5. Architektur und Wartbarkeit

| Element | Nutzen | Kosten / Risiko | Bewertung |
|---|---|---|---|
| Aufteilung Buch IV/VI (72 Dateien, Generator) | Belegt: kurze Dateien gefunden und vollständig gelesen (D > 0, 1386 in A1) | Gering. Reproduzierbarer Generator, byte-identische Rekonstruktion, Neulauf bei Rechtsänderung | **beibehalten, nicht ausweiten**: kein Bedarf für die übrigen fünf Bücher belegt |
| MD-Index in der Fachbibliothek | Technisch abrufbar (D-CIC-04), regulär nie vollständig | Duplikat zum Skill; Drift-Risiko (F07) | **entfernen** |
| Index-Skill | Ein autonomer Abruf (R03/A0, n = 1); trotzdem alte Norm 1388 in A0 | Manuelle Pflege, Name-zu-ID-Reibung; an R01–R03 nicht verallgemeinerbar (Q82-02) | **vorläufig beibehalten** als Navigationshilfe |
| Prompt- und Skilländerungen (0.5.1 → 0.5.2, grep-Regel, Aktivierungsregel) | Kein fachlicher Effekt belegt | Wachsende Anweisungsmenge (Quellenprüfungsskill 14,9k Zeichen) | **einfrieren** |
| Core v0.4.6 | Pipe, Provenienz und Fehlerbehandlung stabil (82/82 offline) | – | **Freeze beibehalten** |

**Spezifischer Risikobereich Kirchenrecht:** ja, für **Normaktualität, Präzision und Synthese über mehrere Dokumente**. Die Rechercheaktivierung ist dagegen ein allgemeines Problem. Daraus folgt kein technischer Sonderweg, sondern eine **fachliche Nutzungsregel** in AP8.3: kirchenrechtliche Auskünfte als Navigationshilfe verstehen und die maßgebliche Norm am Original prüfen.

Der einzige technische Ansatz mit plausibel großer Wirkung auf F03 und F04 wäre ein deterministischer Canon-Abruf nach Nummer. Er wäre eine neue Function, widerspricht dem Freeze, und seine Übertragbarkeit auf DRS:KI ist offen. Deshalb **nicht empfohlen**, nur als Merkposten.

## 6. Findings

| ID | Befund | Evidenz | Auswirkung | Schwere | Kleinste Maßnahme | Notw. |
|---|---|---|---|---|---|---|
| **Q82-01** | Die Einstufung von R03 als PASS\* (und von R01 Lauf 2 als praktischer PASS@3) hält dem Profil v2.1.0 nicht stand: nicht kompensierbarer A0-Fehler (Can. 1388), Täterkreisfehler zu 1386 §1 in A2, Prüfbehauptung ohne Lektüre in A2 | `docs/testing/AP8_2_CIC_INDEX_LIVEBILANZ_2026-11-30.md` @3c5fa42 §4 „Fachliche Schlüsselbefunde“; `ACCEPTANCE_PROFILE.md` Messregeln („Kein schwerer Fehler …“); `tests/runs/AP8_2/R01_T2.md`, `R01_T3.md` | Überschätzt den Fortschritt und die Gebrauchstauglichkeit im Kirchenrecht | hoch | R03 deskriptiv als PARTIAL führen, PASS\* nicht als Fortschrittsbeleg verwenden; Q-04/H-01-Einordnung von A0/A2 durch PO | **zwingend** (Dokumentation) |
| **Q82-02** | Der Index enthält die Orakelnormen von R01, R02 und R03 | `config/local-dev/skills/cic-rechercheindex/SKILL.md` @3c5fa42, Stichwortzeilen „Predigt …“, „Taufe …“, „Beichtgeheimnis …“; `AP7_FACHLICHER_TESTKORPUS_v1.0.md` | Wirksamkeit des Index an diesen Fällen nicht verallgemeinerbar | hoch | Keine Wirksamkeitsaussage; eine solche nur mit vorab formulierten neuen Rechtsfragen (Holdout) | **empfohlen** |
| **Q82-03** | Kein belegter Nettofortschritt gegenüber AP7; der Engpass hat sich zu Auswahl und Synthese verlagert | §3.3; AP7-Abschlussbericht Anhang A (R02 T2, R03 T3) | Weitere Struktur-, Index- oder Prompt-Arbeit hat geringe Erfolgsaussicht | hoch | Technische Optimierung einstellen (PO-Entscheidung) | **empfohlen** |
| **Q82-04** | Unbelegte Prüfbehauptungen des Auswerters treten erneut auf | `R01_T3.md` (Korrektur zu T2); `PO_APPROVAL_V2.1.0.md` (Evidenzhinweis) | Fachurteile in Rechtsfällen nur eingeschränkt belastbar | hoch | Für bewertungsrelevante Orakelprüfungen nur archivierte Abrufbelege (URL, Abschnitt, Datum) oder eine Prüfung durch PO oder Fachperson | **zwingend** vor formaler Bewertung |
| **Q82-05** | Name-zu-ID-Reibung: Index nennt Dateinamen, Werkzeuge verlangen UUIDs, Liste paginiert (50); 38-Zeichen-Fehler passt exakt auf eine nicht auflösbare `file_id` | Upstream OWUI v0.11.4 `builtin.py` (list_knowledge `count=50`, `has_more`; grep `No accessible files found`); Live-Bilanz CIC-F02/F05 | Unnötige Fehlversuche und Rundenverbrauch | mittel | Nur bei einer PO-Entscheidung, weiter zu optimieren: ein Satz im Index-Skill („Datei-IDs mit `list_knowledge` und `count=200` ermitteln; `file_id` ist die UUID, nicht der Dateiname“) | optional |
| **Q82-06** | CIC-F06 (+379 Zeichen) ist exakt durch Zeilennummern-Präfixe erklärbar | Upstream `view_file` (Präfix `f'{n}: '`); Rechnung §4 | Kein Hinweis auf Datenänderung; offener Befund vermutlich gegenstandslos | gering | Zeilenzahl der Taufe-Datei lokal prüfen und den Befund schließen | optional |
| **Q82-07** | Die Unterstützungsstufe der Folgeprompts ist nicht ausgewiesen; A0–A2 kollidiert mit der AP7-Terminologie | Live-Bilanz §4 „Tatsächliche Prompts“; `ACCEPTANCE_PROFILE.md` („Unterstützungsstufen … dokumentieren“) | Vergleichbarkeit und Profilkonformität eingeschränkt | gering | Dialogschritte als S1–S3 bezeichnen, Unterstützungsstufe je Schritt angeben | **empfohlen** |
| **Q82-08** | Drei parallel gepflegte Artefakte ohne Abgleich (MD-Index, Index-Skill, 72 Dateien) | Live-Bilanz CIC-F07, §8 | Drift; widersprüchliche Navigation | mittel | MD-Duplikat aus dem aktiven Bestand lösen. Den systematischen Teil des Index bei Bedarf aus dem Generator-Manifest ableiten, sonst manuell nach Checkliste pflegen | **empfohlen** |
| **Q82-09** | Kirchenrecht ist ein spezifischer Risikobereich (Aktualität, Präzision, Synthese über mehrere Bücher); die Handreichung adressiert das noch nicht | §4–5; AP8.3-Auftrag in der AP7-Disposition | Fachanwender unterschätzen schwer erkennbare Normfehler | mittel | In AP8.3 einen kurzen Abschnitt Kirchenrecht: als Navigationshilfe nutzen, Norm am Original prüfen, auf Reformstände achten (Buch VI 2021) | **empfohlen** |

## 7. Entscheidungsvorlage

| Option | Wirkung | Aufwand | Risiko | QE |
|---|---|---|---|---|
| **A: Optimierung einstellen, Prototypen behalten** (MD-Duplikat lösen, AP8.3 mit Kirchenrecht-Abschnitt, Dokumentationskorrekturen Q82-01/-07) | Sichert den Teilnutzen, beendet Arbeit mit geringer Erfolgsaussicht | gering | Restfehler im Kirchenrecht bleiben und werden über die Nutzungsregel adressiert | **empfohlen** |
| B: Rückfall auf v1.4 (ganze Bücher) | Weniger Artefakte | gering | Verlust des belegten Auffindbarkeitsgewinns | nicht empfohlen |
| C: Weiter optimieren (fünf Bücher aufteilen, Index ausbauen, Promptregeln) | Gering (Q82-03); Messung durch Orakelüberlappung verzerrt | mittel | Wachsende Anweisungs- und Pflegelast | nicht empfohlen |
| D: Neue Function für deterministischen Canon-Abruf | Plausibel hoch für F03/F04 | mittel | Freeze, Pflege, DRS-Übertragbarkeit offen | zurückstellen (gesonderte PO-Entscheidung) |

**Optionaler schlanker Vergleich zur Domänenhypothese**, nur zur Kalibrierung der Handreichung:
- **Fälle:** T01 (DV 12) und T02 (KKK 2267) mit öffentlichen Quellen, dazu eine Wiederholung von R03, um die Reproduzierbarkeit von PASS\* zu prüfen. Zusammen drei neue Chats.
- **Bedingungen:** Konfiguration `d91c7b5`. Folgeprompts nur generisch, ohne inhaltliche Hinweise.
- **Erfasst je Schritt:** Originallektüre ja/nein, falsche präzise Referenzen, unbelegte Prüfbehauptungen, Fehlschlüsse, M/T/E/D.
- **Auswertung:** rein deskriptiv, keine Quote.
- **Voraussetzungen:** T04 und P03 erst nach Klärung von G-03 (geschützte Werke). Lokale DEV-Ergebnisse nicht auf DRS:KI übertragen.

**Reihenfolge:**
1. PO-Entscheidung zwischen Option A und D.
2. Dokumentationskorrekturen (Q82-01, -04, -07).
3. AP8.3 mit Q82-09.
4. Optional der Vergleich.
5. AP8.4 bleibt davon unabhängig.

## 8. Abschließendes Urteil

| Dimension | Urteil |
|---|---|
| Belastbarkeit der SE-Messwerte | Rechnerisch korrekt; Evidenzgrenzen offen ausgewiesen |
| SE-Schlussfolgerungen | Überwiegend zutreffend und vorsichtig formuliert. Zu günstig sind PASS\* bei R03, der praktische PASS@3 bei R01 (Lauf 2) und die implizite Erfolgszuschreibung an den Index (Q82-01, -02) |
| Wirksamkeit von Aufteilung und Index | Auffindbarkeit verbessert [N]; fachlicher Fortschritt **nicht nachgewiesen** |
| Ursache der Restfehler | Vorwiegend modellseitige Auswahl, Synthese und Aktivierung; die technischen Fehlersignaturen sind weitgehend erklärt (F05, F06) |
| Architektur | Angemessen; keine Erweiterung angezeigt |
| Weitere technische Optimierung | **Nicht sinnvoll.** Der aktuelle Stand reicht vorläufig, ergänzt um eine fachliche Nutzungsregel |
| AP8.2-Status | **Nicht abgenommen**; Teilergebnis dokumentiert, L03 und weitere Nachtests separat |

Disposition durch den PO, Umsetzung durch den SE. Dieses Gutachten erteilt keine Freigabe.