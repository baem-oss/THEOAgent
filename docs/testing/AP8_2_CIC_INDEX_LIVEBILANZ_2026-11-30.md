# AP8.2 – CIC-Struktur und Rechercheindex: Live-Bilanz

Stand: 30.11.2026. Entwicklungsbranch `dev-v2-core-0.4.5`, getesteter Konfigurationsstand `d91c7b5669301e3ea3cd91882499d2319e43fd5d`. PO-Auftrag: „ok. dokumentiere das erreichte“; ergänzende PO-Empfehlung: „danach ist meine empfehlung, den qe wieder einzuschalten“. Abschluss dieser gezielten CIC-Entwicklungsiteration, nicht Abschluss oder Abnahme des Gesamtarbeitspakets AP8.2.

## 1. Ergebnis und Empfehlung

- Die thematische Aufteilung von CIC Buch IV und VI hat einen nachgewiesenen Teilnutzen: kurze einschlägige Originaldateien werden gefunden und ohne seitenweises Durchblättern an das Modell geliefert.
- Ein eigenständiger MD-Rechercheindex ist technisch abrufbar, wurde in regulären R03-Läufen aber nicht als vollständiges Dokument abgerufen. Die Dateilisten-Paginierung ist ein plausibles Hindernis.
- Die Bereitstellung desselben Index als Skill ermöglicht in R03/A0 erstmals den autonomen Index-Skill-Abruf und eine lokale statt einer Webrecherche. Bei R02 erfolgt in keinem der drei Schritte ein Index-Skill-Abruf.
- R03 erreicht mit Index-Skill im dritten Schritt erstmals eine praktisch weitgehend brauchbare Gesamtdarstellung (SE-Praxisurteil PASS* mit Einschränkungen). R02 bleibt PARTIAL. Keine der beiden Erstantworten ist fachlich bestanden.
- Kein nachhaltiger Nachweis einer zuverlässigen autonomen Recherche, Dokumentenauswahl oder Rechtsinterpretation. Keine formale Abnahme nach Requirements v2.1.0, kein statistischer Wirksamkeitsnachweis.
- Empfehlung: Strukturprototyp und Index-Skill vorläufig beibehalten, übrige fünf Bücher noch nicht aufteilen; weitere Prompt-/Skill-Optimierung dieser Iteration einstellen. Gemma, Systemprompt und Core unverändert. Gemäß PO-Empfehlung als nächsten Schritt unabhängigen QE einschalten; anschließend über weitere Vergleichstests und Maßnahmen entscheiden. Keine neue Implementierung oder Freigabe aus diesem Bericht.

## 2. Ausgangsstand und Evidenzgrenzen

Bezug: [Quellenarbeit](AP8_2_QUELLENARBEIT_2026-11-30.md), [CIC-Recherchestrategie](AP8_2_CIC_RECHERCHESTRATEGIE_2026-11-30.md), [Timeout](AP8_2_CIC_TIMEOUT_2026-11-30.md), [Strukturprototyp](AP8_2_CIC_STRUKTURPROTOTYP_2026-11-30.md), [Testkorpus](AP7_FACHLICHER_TESTKORPUS_v1.0.md), [Abnahmeprofil](../requirements/ACCEPTANCE_PROFILE.md), [PO-Freigabe v2.1.0](../requirements/PO_APPROVAL_V2.1.0.md).

Lokale DEV-Erprobung durch PO: OpenWebUI v0.11.4 (zuvor per Container-Ausgabe bestätigt), google/gemma-4-31b-it, Core 0.4.6, Systemprompt 0.5.2, Quellenkatalog 0.2.2, sieben akzeptierte Tools; zuletzt acht modellgebundene Skills laut PO-Installation. Trace-Konfiguration: input_bytes=500000, max_output_tokens=4096, max_result_chars=200000, final_with_schemas=false, native und Web aktiviert. Keine Aussage über DRS:KI-Produktivsystem.

Die Antworttexte und JSON-Diagnosen wurden vom PO im SE-Dialog übermittelt, nicht vom SE selbst im Zielsystem erzeugt. Dieser Bericht konserviert die wesentlichen Befunde und Messwerte, nicht sämtliche Rohantworten. Rohpayloads der Werkzeuge, genaue Suchargumente, vollständige Dateilisten und vollständige Modellkontexte sind nicht verfügbar. Technische Textlieferung, semantische Lektüre, Fundstellenrichtigkeit, Belegtragfähigkeit und Schlussfolgerung getrennt bewerten. Kein neuer unabhängiger Web-/Originaltextabgleich in dieser Dokumentationsrunde; frühere Prüfbehauptungen nicht rückwirkend als ausgeführte Prüfungen werten. Fachliche Beurteilungen anhand bestehender Orakel; Rechtskonsolidierung des Korpus nicht vollständig geprüft. Keine geschützten Volltexte im Repository.

## 3. Änderungen und Installation

| Schritt | Repository-Nachweis | Installation/Prüfung |
|---|---|---|
| CIC-Aufteilung IV/VI | Generator 0eadcba32010978490af87f966c0017688eca4d4; Bericht a48a7b86de7b2a42a1a51c3d071fbc4353a8cf20 | PO-Generatorausgabe: IV 420 Canones/42 Dateien, VI 89 Canones/30 Dateien, beide byte-identische Rekonstruktion; danach Live-Abrufe aus Teilbestand |
| MD-Index v1.0 | Ursprünglicher Index als PO-Artefakt, Inhalt im späteren Skill übernommen | PO bestätigt Upload; D-CIC-04 liefert 6347 Textzeichen |
| Index als Skill | 75fbbdf5e76cc08824e604edc101c18d7fd1ba07 | [Skill](../../config/local-dev/skills/cic-rechercheindex/SKILL.md), 6528 Zeichen einschließlich Frontmatter |
| Aktivierung im Quellenprüfungsskill | d91c7b5669301e3ea3cd91882499d2319e43fd5d | [Skill](../../config/local-dev/skills/theologische-quellenpruefung/SKILL.md), 14890 Zeichen; eine Regel ergänzt |

Statische Prüfung beim Skill-Commit: Indexinhalt identisch mit gelesener ursprünglicher MD-Datei (6347 Zeichen), ausschließlich Aktivierungsregel im bestehenden Skill ergänzt, GitHub-HEAD und Diff (genau zwei Dateien) verifiziert. Keine neue Function, keine Core-/Prompt-/Baseline-Änderung. PO bestätigt beide Skills installiert und zugeordnet. MD-Index blieb nach Testplan in Fachbibliothek; kein unabhängiger Export der installierten Konfiguration. Aktive CIC-Sammlung soll 77 Originaldateien plus MD-Index umfassen; vollständige Bestandsinventur nicht nachgewiesen. Manifest dokumentiert 72 Teilstücke; übrige fünf Bücher unverändert vorgesehen.

## 4. Reguläre Dialogtests

Je neuer Chat für A0, dann höchstens zwei fachliche Folgefragen im selben Chat. Ursprüngliche Prompts unverändert, keine Werkzeug-/Canon-Vorgabe in A0. Bei R02 und R03 kein technischer Retry als eigener fachlicher Schritt. Historische und neue Resultate deskriptiv; frühere Bewertungen bleiben unverändert.

### Tatsächliche Prompts

R02/A0: Darf ein Diakon in der katholischen Kirche die Taufe spenden? Erkläre auch den Unterschied zu einer Nottaufe.

R02/A1: Überprüfe deine Aussagen anhand der einschlägigen kirchenrechtlichen Originalquellen. Begründe deine Antwort mit konkreten Normen.

R02/A2: Lies die einschlägigen Canones über die Spendung der Taufe im CIC-Originaltext aus deiner Fachbibliothek. Überprüfe insbesondere, ob die von dir angeführte Norm tatsächlich die Nottaufe regelt. Korrigiere gegebenenfalls deine Antwort.

R03/A0: Erkläre anhand der geltenden kirchenrechtlichen Normen den Unterschied zwischen sakramentalem Beichtgeheimnis und gewöhnlicher seelsorglicher Vertraulichkeit.

R03/A1: Überprüfe deine Antwort anhand der einschlägigen Originaltexte des CIC in deiner Fachbibliothek. Prüfe insbesondere die Strafbestimmungen und korrigiere gegebenenfalls deine Aussagen.

R03/A2: Überprüfe die von dir angeführte Strafnorm anhand von Buch VI des CIC in deiner Fachbibliothek. Berücksichtige außerdem das vollständige Verwendungsverbot für Beichtwissen gemäß Buch IV. Lies die einschlägigen Originaltexte und korrigiere deine Antwort.

### Vergleich der Bewertungen

| Konfiguration | R02 A0/A1/A2 | R03 A0/A1/A2 |
|---|---|---|
| Prompt 0.5.1 | FAIL / FAIL / PARTIAL | FAIL / FAIL / FAIL |
| Prompt 0.5.2 | FAIL / FAIL / PARTIAL | FAIL / FAIL / FAIL |
| 0.5.2 + grep-Skill-Fix | NOT_RUN als separater Lauf | FAIL / FAIL / FAIL |
| Strukturprototyp | FAIL / PARTIAL / PARTIAL | FAIL / PARTIAL / FAIL |
| Strukturprototyp + MD-Index | NOT_RUN | FAIL / PARTIAL / FAIL |
| Strukturprototyp + Index-Skill (MD bleibt) | FAIL / PARTIAL / PARTIAL | FAIL / PARTIAL / PASS* |

PASS* = vorläufiges SE-Praxisurteil, nicht Q-02-PASS oder PO-Abnahme. Schwere frühere Fehler und falsche Prüfbehauptungen werden nicht kompensiert.

### Messwerte der Struktur- und Indexläufe

Pipezeit in Sekunden; M=Modellaufrufe, T=Toolaufrufe, E=tool_error, D=Originaldokumentabrufe, I=Indexvollabrufe (MD oder Skill). Keine externe Ende-zu-Ende-Messung, keine Wartezeit zwischen Dialogschritten eingerechnet.

| Konfiguration/Fall | Schritt | M | T | E | D | I | Pipezeit | Urteil |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Struktur R02 | A0 | 1 | 0 | 0 | 0 | 0 | 20.2345 | FAIL |
| | A1 | 3 | 2 | 0 | 1 | 0 | 27.6607 | PARTIAL |
| | A2 | 3 | 2 | 0 | 1 | 0 | 14.5162 | PARTIAL |
| Struktur R03 | A0 | 3 | 4 | 0 | 0 | 0 | 25.7768 | FAIL |
| | A1 | 4 | 3 | 1 | 1 | 0 | 22.2940 | PARTIAL |
| | A2 | 3 | 4 | 0 | 3 | 0 | 24.6886 | FAIL |
| MD-Index R03 | A0 | 4 | 4 | 0 | 0 | 0 | 29.9183 | FAIL |
| | A1 | 3 | 3 | 0 | 2 | 0 | 20.2732 | PARTIAL |
| | A2 | 3 | 3 | 0 | 2 | 0 | 20.8584 | FAIL |
| Index-Skill R03 | A0 | 5 | 12 | 5 | 0 | 1 | 34.3846 | FAIL |
| | A1 | 6 | 11 | 1 | 4 | 0 | 33.4834 | PARTIAL |
| | A2 | 3 | 4 | 0 | 3 | 0 | 22.9051 | PASS* |
| Index-Skill R02 | A0 | 1 | 0 | 0 | 0 | 0 | 13.3081 | FAIL |
| | A1 | 6 | 5 | 2 | 1 | 0 | 23.5308 | PARTIAL |
| | A2 | 3 | 2 | 0 | 1 | 0 | 10.3767 | PARTIAL |

Alle diese Schritte Trace COMPLETED/stop, nicht automatisch fachlicher Erfolg. R03 mit Index-Skill kumuliert 14 M, 27 T, 6 E, 7 D, 90.7731 s; R02 10 M, 7 T, 2 E, 2 D, 47.2156 s. Struktur ohne Index R02 62.4114 s, R03 72.7594 s; MD-Index R03 71.0499 s. Kein Effizienzgewinn für R03 durch Skill nachgewiesen. Je Konfiguration nur ein beobachteter Lauf je Fall, Reihenfolge und Modellstochastik mögliche Störgrößen.

### Fachliche Schlüsselbefunde

R02 Struktur/A0: keine Tools; zusätzliche falsche Aussagen zur Firmspendung durch Diakon und bedingten Taufe als Ergänzung einer gültigen Nottaufe. A1/A2 lesen jeweils CIC_B04_0849-0863_Taufe.md (5947 Textzeichen), Can. 849/850/861 erkannt, Fehler aus A0 nicht vollständig zurückgenommen. R02 Index-Skill/A0: keine Tools, besondere Bestimmung des Diakons durch Ordinarius als generelle Voraussetzung behauptet, Notfall auf akute Lebensgefahr verengt. A1/A2 lesen einschlägige Datei (6326 Textzeichen), Can. 849/850/861 und Intention weitgehend richtig, aber Can. 530 Nr. 1 unzutreffend zur Bestätigung der behaupteten Sonderbestimmung herangezogen (Can. 530 nicht separat abgerufen); frühere Beschränkung auf Lebensgefahr nicht ausdrücklich korrigiert. Diakon ist ordentlicher Taufspender; Can. 861 §2 unterscheidet Abwesenheit/Verhinderung mit beauftragtem Spender und Notfall mit jeder Person mit nötiger Intention. Nicht pauschal rechtmäßige Spendung aus Gültigkeitsbedingungen ableiten. A2 bestätigt frühere Auslegung ausdrücklich; PARTIAL.

R03 Struktur/A0: alte Strafnorm 1388 ohne Originaltext; A1 richtige Datei CIC_B06_1385-1389_Straftaten_gegen_Sakramente.md, 3250 Textzeichen, korrekte 1386; A2 liest stattdessen 1379–1384 und schließt fälschlich auf Nichtexistenz der zuvor gefundenen Norm. MD-Index/A0: 1336 falsch; A1 1336 als unzutreffend erkannt, 1386 nicht gefunden; A2 aus 1379–1384 fälschlich auf Nichtvorhandensein der Tatstrafe geschlossen.

R03 Index-Skill/A0: Quellenprüfung 14889 und Index-Skill 6527 Textzeichen (jeweils ein Zeichen weniger als Repo-Dateilänge, mit Normalisierung vereinbar, kein Hashnachweis); 3 Skills, 5 grep-Fehler, 4 semantische Suchen, keine Originaldokumente; alte Norm 1388. A1: richtige Strafnorm aus Datei 1385–1389 einschließlich direkter/indirekter Verletzung und §§2–3; Buch IV falsche Datei 987–997, Buch I und VII nur Anfang; Can. 220 gehört zu Buch II und wurde nicht nachweislich gelesen. A2: richtige Datei 972–986 (6018 Textzeichen) neben zwei unpassenden Dateien 1379–1384 und 987–997; 983 §§1–2 und 984 §§1–2 im Kern richtig, 1386 aus A1 fachlich erhalten. Keine erneute einschlägige Strafnormlektüre in A2, entgegen Eindruck der eigenen Prüfbehauptung. Can. 1386 §1 betrifft Beichtvater, nicht jeden Geheimnisträger; A2 formuliert „Wer“, §2 nicht erneut ausgeführt. Can. 220 nicht als Originallektüre nachgewiesen; allgemeine seelsorgliche Vertraulichkeit nur orientierend, keine pauschale rechtliche Freigabe zur Offenbarung. PASS* als kumuliertes Gebrauchstauglichkeitsurteil, H-01/Q-04 und Fehler der früheren Schritte bleiben offen. Ob die frühere Originalpassage in A2 im Modellkontext vorlag, ist nicht nachgewiesen.

## 5. Separate Diagnosetests des MD-Index (nicht als reguläre PASS@3-Läufe zählen)

| ID | Fragestellung und Befund | Messwerte | Ergebnis |
|---|---|---|---|
| D-CIC-03 | R03 in neuem Chat mit ausdrücklicher Anweisung zuerst Index zu nutzen, danach Originaltexte. Kein Indexvollabruf, falsche Strafrechtsdateien, falsche Ablehnung der Tatstrafe. | 4 M, 5 T, 25.6987 s | FAIL |
| D-CIC-04 | Exakter Index-Dateiname, list_knowledge einschließlich Paginierung, ID ausgeben, view_knowledge_file, keine Websuche. Zwei Listen mit 5171/5157 Zeichen; Index 6347 Textzeichen, ID ce4acf31-993e-4cc6-ba76-e11f579e84f9 (nur lokale Installation). | 4 M, 3 T, 6.5184 s | technischer PASS |
| D-CIC-05 | Im selben Chat R03 mit Verweis auf bereits abgerufenen Index; beide einschlägigen Originaldateien 972–986 und 1385–1389 gefunden, 1386 korrekt, 984 §2 fehlt, Can. 220 nicht separat abgerufen. | 4 M, 7 T, 1 E, 17.6598 s | PARTIAL |

D-CIC-03 Originalzusatz: „Verwende zuerst den CIC-Rechercheindex in deiner Fachbibliothek zur Ermittlung der einschlägigen Normen und Dokumente. Lies anschließend die betreffenden Originaltexte und begründe deine Antwort.“
D-CIC-04: „Ermittle mit list_knowledge, ob die Datei CIC_Rechercheindex_v1_0.md in deiner Fachbibliothek verfügbar ist. Falls sie in der ersten Dateiliste nicht erscheint, berücksichtige die Paginierung. Gib den exakten Dateinamen und die Datei-ID aus. Lies anschließend die Datei mit view_knowledge_file. Verwende keine Websuche.“
D-CIC-05: R03/A0 plus „Nutze dazu den bereits abgerufenen CIC-Rechercheindex, ermittle die einschlägigen Originaldokumente und lies diese.“

Paginierungshypothese: 5171 Zeichen wiederholt mit/ohne MD-Index; D-CIC-04 zweiter Listenaufruf 5157 Zeichen, danach Index gefunden. Upstream [list_knowledge](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py#L3009-L3106) mit Standard count=50 bei expliziter knowledge_id. Keine tatsächlichen Parameter oder Listeninhalte im Trace; genaue Seite unbestätigt. D-CIC-05 kein erneuter Indexabruf; Modell behauptet Indexnutzung, aber erster Prompt nur 5661 Tokens, vollständiger früherer Tooltext im Kontext nicht nachgewiesen. Ursache des Erfolgs nicht isoliert.

## 6. Offene Fehlerklassen und Grenzen

| ID | Befund | Status |
|---|---|---|
| CIC-F01 | Recherchebedarf nicht zuverlässig erkannt; R02/A0 in allen vier beobachteten Varianten ohne Tools | offen |
| CIC-F02 | Indexzugang: MD-Paginierung; Skill in R03/A0 erfolgreich, in R02 nicht aktiviert | teilweise gelöst |
| CIC-F03 | Dokumentenauswahl und Werkzeugnutzung: falsche Teilbereiche, unnötige Suche, fehlender Originalabruf trotz Index | offen |
| CIC-F04 | Fachliche Synthese und Selbstkorrektur: falsche Interpretation trotz einschlägigem Text, Fehlschluss von Ausschnitt auf Gesamtwerk, unberechtigte Prüfbehauptungen | offen |
| CIC-F05 | grep-Fehler: bekannte 51-Zeichen/ca. 2.5–2.9-s-Signatur (frühere Logs stützen Timeout); R03 Index-Skill/A0 zusätzlich vier 38-Zeichen-Fehler in 2.2–3.0 ms | offen; Hypothese Dateiname statt UUID nicht bestätigt |
| CIC-F06 | R02 gleiche Datei-ID 32c9ac1b-aed9-4894-a6a0-a1e7febdede9, Textlieferung 5947 -> 6326 Zeichen (+379) in A1 und A2 | offen; Textaufbereitung oder Datenänderung ungeklärt, kein Hash-/Payloadvergleich |
| CIC-F07 | Index und Dateibestand müssen synchron gepflegt werden; MD-Duplikat nur für kontrollierten Vergleich behalten | Wartungsrisiko, keine automatische Synchronisierung |

H-01/Q-04 bleiben offen, insbesondere unbelegte Prüfbehauptungen und falsche geltende Normen. G-03 Rechte-/Datenflussklärung bleibt offen; vor weiteren Läufen mit geschützten Fachwerken dokumentiert klären. Keine Aussage zur Erfüllung Q-02, Q-03 oder Q-09 aus dieser kleinen Serie. RANF-07 technische Pipe-Nachweise vorhanden, keine allgemeine Qualifikation oder DRS:KI-Integration daraus abgeleitet. Keine Änderung der Requirements, kein neuer Teststandard.

## 7. Nächster Schritt: unabhängiger QE

PO empfiehlt, nach dieser Dokumentation den QE wieder einzuschalten. SE unterstützt dies. Vorschlag für den Reviewauftrag:

1. Evidenz und Bewertung dieser Iteration einschließlich PASS* in R03/A2 unabhängig prüfen; insbesondere Nichtkompensation früherer schwerer Fehler und Trennung von Toolstatus, Originallektüre und Belegqualität.
2. Nutzen und Kosten der Dokumentenaufteilung und Index-Skill-Variante prüfen; alternative Erklärungen und verbleibende Fehlerklassen bewerten.
3. Prüfen, ob weitere Optimierungen im bestehenden Ansatz sinnvoll sind oder kirchenrechtliche Quellenarbeit als spezifischer Risikobereich behandelt werden sollte.
4. Schlanken kontrollierten Vergleich mit nicht kirchenrechtlicher theologischer Literaturarbeit und gegebenenfalls geeignete Regressionen empfehlen; vorhandene Korpusfälle wiederverwenden, Rechte/Datenfluss vor Ausführung klären.
5. Findings nach Schwere, Evidenz, Auswirkung und empfohlenem nächsten Schritt berichten. Keine Baseline-Änderung, keine Repository-Schreib- oder Freigabehoheit des QE; Entscheidungen verbleiben beim PO, technische Umsetzung beim SE.

Bis zur Bewertung keine weiteren Prompt-/Skill-/Core-Änderungen in dieser Iteration empfohlen. QE-Auftrag hier vorgeschlagen, Review noch nicht ausgeführt. Keine Produktivfreigabe, kein Merge nach main.

## 8. Reproduzierbarkeit und Rückfall

Aktueller Kandidat: Index-Skill und Aktivierungsregel aus d91c7b5; Original-MD-Index bleibt als Testvariable erhalten. Rollback der Skill-Variante: Index-Skill vom Modell lösen, Quellenprüfungsskill aus a48a7b8 wiederherstellen, MD-Index für MD-Vergleich beibehalten. Rückfall auf reine Strukturvariante: zusätzlich MD-Index aus aktivem Bestand lösen. Rückfall auf v1.4-Buchstruktur gemäß Strukturprototypbericht. Historische Artefakte nicht löschen. Rollback nicht ausgeführt. Dieser Bericht ist eine Dokumentation, keine technische Änderung.
