# QE-Gutachten – AP8.2 Abschlussbilanz und Grenzen der Quellenarbeit

**Datum:** 01.12.2026 · **Gutachter:** unabhängiger QE (Claude) · **Auftrag:** [2026-12-01-QE-REVIEWAUFTRAG_AP8_2_ABSCHLUSSBILANZ.md](2026-12-01-QE-REVIEWAUFTRAG_AP8_2_ABSCHLUSSBILANZ.md)
Keine Schreib-, Baseline-, Merge- oder Freigabehoheit. Keine Repository-Änderung, keine Live-Tests. Gutachten an PO zur unveränderten Archivierung.

## 0. Ergebnis in Kürze

Drei Ebenen sind strikt zu trennen:

| Ebene | Befund |
|---|---|
| **Abschluss der Versuchsreihe** | **Vertretbar und zu bestätigen.** Vier aufeinanderfolgende Navigationseingriffe haben keinen reproduzierbaren Nutzen gezeigt: Index-Skill, Literal-grep-Skill, Monats-MD und Sammlungsbeschreibung. Die dominanten Fehler liegen bei Rechercheaktivierung und fachlicher Auswertung, nicht bei der Erschließung. Die Bilanz ist mit Präzisierungen zu übernehmen (AB-02 bis AB-06, AB-09). |
| **Erfüllungsstand der Requirements** | **Formal nicht erfüllt.** Maßgeblich bleibt AP7 mit Q-02 = 19/40 formalen PASS (Ziel 36/40) und einem schweren Fehler. AP8.2 enthält keine formalen Korpusläufe und ändert diesen Stand nicht. Für Kirchenrecht, liturgische Normen und Feiervorbereitung zeigt die Stichprobe weiterhin schwere Fehler und Belegfehler. |
| **Produktabnahme** | **Nicht möglich und nicht beantragbar.** Korpus und Orakel sind nicht fixiert, die Orakel sind nicht quellenbelegt. G-03, die DRS:KI-Integration (N-04) sowie T-01 bis T-08 und die Schutzfälle sind offen. Zulässig bleibt der Einsatz als fachlich geführte DEV-Assistenz. |

**Empfehlung:** Freeze beibehalten. Keine weitere Optimierung. Sammlungsbeschreibung zurückbauen. Handreichung um einen Satz ergänzen (v1.0.1, PO-Entscheidung). Als Nächstes G-03 klären und über das Ziel entscheiden: formale Abnahmevorbereitung oder Beschränkung des Einsatzzwecks (§10).

## 1. Geprüfte Grundlage

| Gegenstand | Stand |
|---|---|
| Branch HEAD | `ca7aad0`. Diff zu Referenz `496ca40`: nur der Auftrag. Seit `d0426a1`: ausschließlich `docs/` |
| Core v0.4.6 | Blob `44bead82…`, unverändert (Freeze) |
| Systemprompt v0.5.2 | Blob `a557063e…` |
| Offline-Tests | erneut lokal ausgeführt: **82/82 OK** (keine Änderung gegenüber dem Vorgutachten erwartet) |
| Archiviertes Vorgutachten | `762ff4a` inhaltsgleich mit dem gelieferten Text; einzige Abweichung ist der fehlende abschließende Zeilenumbruch |
| Upstream OpenWebUI v0.11.4 | wie im Vorgutachten; zusätzlich `utils/json_codec.py` |
| Amtliche Quellen | vatican.va und liturgie.drs.de sind in der QE-Umgebung **gesperrt**. Kein Originalabgleich möglich |

Alle Live-Angaben sind Sekundärevidenz aus PO-Traces und SE-Bericht. Rohantworten und Rohpayloads lagen nicht vor. Sie waren für die hier getroffenen Aussagen auch nicht erforderlich. Für eine fachliche Neubewertung einzelner Läufe wären sie beim PO anzufordern.

## 2. Kontrollrechnung

| Fall | M | T | Fehler | Pipe ms | Bericht |
|---|---:|---:|---:|---:|---|
| R03 | 13 | 18 | 3 | 90303.2 | ✓ |
| R02 (inkl. Retry) | 7 | 3 | 1 | 34022.5 | ✓ |
| R01 | 10 | 14 | 2 | 96819.7 | ✓ |
| R04-NEU | 9 | 6 | 2 | 64890.8 | ✓ |
| **Summe** | **39** | **41** | **8** | **286036.2** | Bericht: 286036.9 (**Δ 0,7 ms**) |

Die Toolfolgen je Schritt stimmen mit den Zählungen überein. Das gilt auch für Kalender T2, T2-B und T2-C mit 10, 4 und 8 Tools. Der R03-Altvergleich (14/27/6, 90773.1 ms) stimmt mit der CIC-Livebilanz überein.

**Zusätzliche Arithmetik, statisch und belastbar:**

- **Listenlängen:** Die neue Beschreibung verlängert die Rückgabe um 339 Zeichen.
  - Seite 1 (5171) ergibt so **5510**, Seite 2 (5182) ergäbe 5521, die Vollliste (10797) ergäbe ≈ 11136.
  - Alle fünf Listenaufrufe nach der Änderung lieferten exakt 5510 Zeichen (T2-B, T2-C, R03 S2/S3, R02 S3).
  - Das ist mit der Default-Seite 1 vereinbar, nicht mit `count=200`. Der Kernhinweis der Beschreibung wurde in keinem Lauf befolgt.
- **Beschreibungswortlaut:** Der dokumentierte Text ergäbe +341 Zeichen (`ensure_ascii=False`). Die beobachteten +339 passen exakt zu einem einfachen statt eines doppelten Zeilenumbruchs. Der installierte Wortlaut ist also wahrscheinlich nicht zeichengleich mit dem dokumentierten. Inhaltlich ist das unerheblich, eine Verifikation steht aber aus.
- **51-Zeichen-Fehler:** Die Länge entspricht exakt `{"error": "Search exceeded 2s, narrow the pattern"}`. Das ist das Upstream-`MatchBudgetExceeded` mit Standard-Codec (stdlib-JSON, solange `ENABLE_ORJSON` nicht gesetzt ist). Es ist upstream nur für Muster erreichbar, die als Regex erkannt werden. Die Serverlogs vom 30.11. bestätigen den Mechanismus. Alle 8 CIC-Toolfehler sind diese Signatur, also 19,5 % der ausgeführten Tools.
- **Kalender:** 13.12.2026 ist der 3. Adventssonntag, 06.12.2026 der 2. Advent. Das Kirchenjahr ab dem 29.11.2026 hat Lesejahr B und Werktagsreihe I. Rechnerisch verifiziert. Der T2-C-Fehler ist eine Verwechslung mit dem Vorsonntag.

## 3. Testdesign und Einstufungen

**Was trägt:** Die Prompts von T2, T2-B und T2-C sind identisch, jeweils in neuem Chat. R02 und R03 verwenden identische fachliche Prompts. Die R01-Abweichung ist offengelegt. Für R04 sind Orakel und Prompts vorab fixiert. Technisches COMPLETED, Quellenstatus und fachliche Einstufung werden durchgehend getrennt. Keine Kausalbehauptungen. „Kein Schluss auf generelle Unbrauchbarkeit“ ist korrekt.

**Was zu präzisieren ist:**

- **Vergleichsgruppen R02/R03 (AB-04):** Seit den Altläufen vom 30.11. wurde nicht nur die Beschreibung geändert.
  - Der MD-Index wurde entfernt (Q82-08) und die Dezember-MD ergänzt.
  - „Nur Sammlungsbeschreibung als beabsichtigte Änderung“ gilt gegenüber T2-alt, nicht gegenüber R02/R03-alt.
- **R02-Retry (AB-05):** Der einmalige technische Retry entspricht dem SE-Standardvorschlag des Profils. Allerdings gilt:
  - S2 und S2-R1 enthalten keine fachliche Leistung. Der als „S3“ geführte Schritt ist nach Profil der **zweite** fachliche Schritt.
  - Die beiden leeren Antworten sind Q-01/Q-06-Fehlleistungen und nicht durch den späteren Schritt umwertbar.
  - Nach dem Wortlaut des Profils („ohne fachliches Ergebnis nach zulässigem Retry bleibt der Lauf FAIL“) ist R02 formal als FAIL zu führen. Das deskriptive Ende PARTIAL bleibt daneben zulässig.
- **Harte und schwere Fehlerklassen nicht ausgewiesen (AB-02):** Deskriptiv liegen vor:
  - R03 S1 Can. 1388: falsche entscheidungserhebliche geltende Norm, das heißt ein schwerer Fehler.
  - T2-C: Eintrag des 6.12. als Beleg für den 13.12., das heißt ein falscher Beleg (Q-04).
  - R04: Prüfaussagen ohne vollständigen Abrufnachweis; als H-01-Verletzung zu prüfen.
  - Formal sind diese Fälle mangels vorab fixierter Fehlerklassifikation nicht quotierbar. Für die Risikoentscheidung des PO müssen sie aber sichtbar sein.
- **R04 ist kein Holdout (AB-06):** Die Ehe-Stichwortzeile des Index-Skills enthält Can. 1055, 1086 und 1124 (Q82-02). Das ist hier ohne Wirkung, weil kein Indexabruf erfolgte. Als „neuer unabhängiger Fall“ darf R04 aber nicht dienen.

## 4. Fachliche Stichprobe

Ein Originalabgleich war nicht möglich (§1). Die folgenden Einschätzungen beruhen auf QE-Fachwissen und sind **unverifiziert**. Sie ersetzen keine Prüfung durch eine qualifizierte Person.

| Fall | Orakel | QE-Einschätzung |
|---|---|---|
| Kalender 13.12.2026 | Jes 61,1–2a.10–11; Lk 1,46b–48.49–50.53–54; 1 Thess 5,16–24; Joh 1,6–8.19–28; B, Gaudete | Datum, Sonntag, Lesejahr und Werktagsreihe sind rechnerisch verifiziert. Die Referenzen entsprechen dem QE-Kenntnisstand für den 3. Advent B, der Abgleich mit dem DRS-Direktorium fehlt (Q82-04). |
| R01 | Cann. 766, 767; RS 64–66, 74 | Orakel tragfähig. Für die Diözese Rottenburg-Stuttgart sind die nach Can. 766 maßgeblichen Bestimmungen der Bischofskonferenz zu ergänzen bzw. zu prüfen. Can. 907 als Hauptbegründung zu Recht als unpassend gewertet. |
| R02 | Cann. 849, 850, 861 | Orakel tragfähig. „Starre Ersatzspenderhierarchie“ als Fehler zutreffend: Can. 861 §2 unterscheidet Verhinderung (beauftragte Person) und Notfall (jeder Mensch mit rechter Intention). |
| R03 | Cann. 983, 984, 1386 | Orakel tragfähig. 1388 ist die vor 2021 geltende Zählung, der Fehler ist schwer. „Wer“ als Subjekt ist nur für §1 falsch (dort der Beichtvater). §§2–3 erfassen andere Personen, die Bewertung muss das unterscheiden. |
| R04 | Cann. 1086 §§1–2, 1124–1125, 1055 §2 | **Orakel lückenhaft (AB-06):** Für die gefragte „Rechtsgrundlage der Dispens“ fehlen Can. 1078 §1 (Zuständigkeit Ortsordinarius) und Can. 1126 (Bischofskonferenz). Die Wertung zu 1129 ist zutreffend: Can. 1129 erstreckt Cann. 1127–1128 auf Religionsverschiedenheit und ist keine Dispensgrundlage. |

## 5. Architekturfolgerungen

| Ebene | Evidenz | Würdigung |
|---|---|---|
| Rechercheaktivierung | CIC S1: in 0/4 Läufen lokaler Dokumentabruf, 3/4 ganz ohne Tools. L03-MD S1: nur Web. Kalender-Prompts mit ausdrücklichem Bibliotheksbezug: Recherche in 3/3 aktiviert. | Dominanter Engpass bei Rechtsfragen ohne ausdrücklichen Quellenauftrag. Er ist durch Navigation nicht adressierbar. Eine Pipe-erzwungene Recherche widerspräche RANF-07. |
| Erschließung | T2-B fand die MD über query und grep, obwohl die Liste sie nicht zeigte. R02/R03/R04 fanden in S2/S3 einschlägige Dateien. R01 las keine lokale Datei. | Die Abkehr von Paginierung als Hauptursache ist **begründet**: Die Liste war in allen Läufen nur Seite 1, und gefunden wurde dennoch. Die Architektur reicht für den Zugang technisch aus. |
| Auswahl | R03: dieselben zwei falschen Views in S2 und S3. T2-C: richtige PDF, falscher Datumseintrag. | Teilursache. Weitere Navigationshilfen haben das bisher nicht verbessert. |
| Technische Störungen | 8/41 CIC-Tools sind Regex-Timeouts (≈ 2,5 s je Aufruf). R02 mit zwei leeren Antworten. | Real, aber nicht ergebnisbestimmend. Eine Abhilfe wäre nur im Core möglich (Freeze). Kandidat für eine spätere Core-Revision, keine Empfehlung jetzt. |
| Kontextumfang | R01: Webabrufe mit 196676 und 160214 Zeichen, prompt_tokens 7866 → 61850, Ergebnis PARTIAL | Plausibler Störfaktor für die Synthese, n=1, keine Kausalität. Ein kleinerer `MAX_RESULT_CHARS`-Valve würde den RS-Zugang blockieren. Nicht empfohlen. |
| Auswertung | R04 S2 verweist falsch auf 1129, obwohl die Datei 1123–1133 vorlag. R02 S3 bleibt nach Lektüre von 861 bei der Hierarchie. T2-C liest den Eintrag falsch. | **Zweiter dominanter Engpass.** Fehler bei geliefertem Originaltext sind durch Werkzeug- oder Navigationsänderungen nicht behebbar. |

Die vorhandene Werkzeugarchitektur ist damit für den **Zugang** hinreichend. Für die **Requirements** F-03, F-13 und F-14 ist sie es nachweislich nicht, und keine geprüfte Architekturänderung adressiert die Ursachen.

## 6. Verhältnismäßigkeit und SE-Empfehlung

Ich habe die SE-Empfehlung, die Optimierungsreihe zu beenden, gegen mögliche risikoarme Alternativen geprüft:

- **`search_knowledge_files` freigeben:** löst kein beobachtetes Problem (QN-05).
- **Erzwungene Recherche bei Normfragen:** widerspricht RANF-07 und der PO-Architekturentscheidung.
- **Weitere Prompt-, Skill- oder Korpushinweise:** In 5/5 Listenaufrufen wurde der Beschreibungshinweis nicht befolgt. Der Literal-grep-Skill hat die Timeouts nicht verhindert. Q82-03 bestätigt sich.
- **Valve-Anpassung:** Zielkonflikt mit dem Zugang zu Webquellen.
- **Modellwechsel:** ausgeschlossen.

**Ergebnis: Die Beendigung ist technisch vertretbar und wirtschaftlich geboten.** Bei n=1 je Konfiguration wären selbst echte kleine Effekte nicht messbar. Weitere Iterationen würden nur Rauschen erzeugen.

**Widerspruch an einer Stelle:** Das Ende der Optimierung darf nicht als „Architektur ausreichend“ oder „Quellenarbeit gelöst“ gelesen werden. Die offene Frage ist keine technische mehr, sondern eine Ziel- und Abnahmefrage (§10).

## 7. Fachanwender-Handreichung v1.0.0

Die Handreichung deckt drei von vier geforderten Punkten gut ab:

- Abrufnachweis ist kein Prüfsiegel (§4, Z. 40–51).
- Normen und Fundstellen sind unabhängig zu kontrollieren (§4 Prüffragen, §5).
- Keine verbindliche Rechtsauskunft ohne fachliche Prüfung (§1 Z. 9, §5 Z. 76).

**Lücke (AB-10):** Dass nach Budgetende oder technischer Unvollständigkeit nicht automatisch weitergearbeitet wird, steht nirgends.

- T2-alt hat weitere Recherche angekündigt und ist mit INCOMPLETE/budget geendet. R02 hat zweimal leer geantwortet.
- Z. 28 („statt dieselbe Frage unverändert mehrfach zu stellen“) rät zudem gerade bei technischen Ausfällen falsch.

**Minimale Korrektur:** Nach Z. 34 in §3 einfügen:

> Kündigt THEOAgent eine weitere Recherche an oder endet eine Antwort mit dem Hinweis, die Bearbeitung sei technisch unvollständig, arbeitet er nicht selbstständig weiter. Wiederholen Sie den Auftrag oder grenzen Sie ihn ein; bei einer leeren Antwort oder reinen technischen Fehlermeldung ist eine unveränderte Wiederholung sinnvoll.

**Optional in §5 nach Z. 65:**

> Erste Antworten auf Rechtsfragen entstanden in den Tests häufig ohne Abruf des Normtexts; zeigt der Quellenstatus keinen Quelltextabruf, behandeln Sie genannte Canones als ungeprüft.

Beides würde als v1.0.1 eine PO-Entscheidung erfordern. Bis dahin bleibt v1.0.0 gültig, und die AP8.3-Abnahme bleibt bestehen. Keine stillschweigende Änderung.

## 8. Erfüllungsstand der Requirements (Auszug, ohne neue Schwellen)

| Anforderung | Stand | Beleg |
|---|---|---|
| Q-02 (≥ 36/40 PASS@3, 0 schwere Fehler) | **nicht erfüllt** | AP7: 19/40, 1 schwerer Fehler. AP8.2: keine formalen Läufe, 0/4 CIC-PASS@3 deskriptiv |
| Q-04/Q-05/Q-12 (jeweils 0) | **in Stichprobe verfehlt** | T2-C falscher Beleg (deskriptiv, AB-02) |
| H-01 | technisch gestützt, fachlich **Verstöße zu prüfen** | Statusanzeigen offline 82/82; R04-Prüfaussagen, R03-A2 (Q82-01) |
| H-03 (Treffer ≠ Lektüre) | **technisch nachgewiesen (lokal)** | `source_status`/`search_provenance`, Offline-Tests |
| F-03, F-13 | **in Stichprobe verfehlt** | S1-Aktivierung 0/4, falsche geltende Norm R03 S1 |
| F-04 | teilweise gestützt | Bei ausdrücklichem Lektüreauftrag lokale Abrufe in R02/R03/R04, Auswertung lückenhaft |
| F-06, Q-01, Q-06 | teilweise gestützt | Hinweis auf technische Unvollständigkeit vorhanden; zwei leere Antworten in R02 sind Q-01-Fehlleistungen |
| F-14 | **in Stichprobe verfehlt** | L03 FAIL, isolierter Kalender 1/3 |
| Q-10 | erfüllt im Testdesign | Keine technischen Anweisungen als PASS-Voraussetzung, T1 nur diagnostisch |
| Q-09 | nicht geprüft | Nur Pipezeiten, keine Ende-zu-Ende-Messung |
| RANF-07 | lokal gestützt, DRS:KI offen | Traces und Offline-Tests; N-04 offen |
| RANF-08 | nicht erfüllt | Kein bestandener Abnahmekorpus für Gemma |
| SP-01, SP-05, DAT-01 (G-03) | **offen** | Keine Betreiberklärung |
| T-01 bis T-08, Schutzfälle, Q-11 | überwiegend nicht geprüft | AP7-Bericht §153 |

## 9. Findings

| ID | Befund | Beleg | Schwere | Auswirkung | Kleinste Maßnahme |
|---|---|---|---|---|---|
| **AB-01** | Abschluss der Reihe, Requirements-Stand und Abnahme werden im Bericht getrennt. Der maßgebliche formale Stand (AP7, Q-02 19/40) wird aber nicht genannt. | AP7-Bericht Z. 9, 127 | hoch | Risiko, AP8.2-Teilerfolge als Fortschritt zur Abnahme zu lesen | Im PO-Entscheidungsvermerk ausdrücklich festhalten |
| **AB-02** | Schwere und harte Fehlerklassen der AP8.2-Läufe sind nicht ausgewiesen | R03 S1 (1388), T2-C (Q-04), R04 (H-01 prüfen) | hoch | Unterschätzung des Normrisikos | Deskriptiv ergänzen, als formal nicht quotierbar kennzeichnen |
| **AB-03** | Sammlungsbeschreibung ohne Wirkung; installierter Wortlaut nicht verifiziert | 5/5 Listen = Seite 1 (5510); T2-C liest ab Dokumentanfang; Δ 339 statt 341 | mittel | Wirkungslose Anweisung im Datenkanal; Störgröße für künftige Vergleiche | **Rückbau** auf „Kuratierter Wissenscorpus“ (reversibel, W2) |
| **AB-04** | Vergleich R02/R03 ist nicht einvariablig | Q82-08-Umsetzung, Dezember-MD, Beschreibung | mittel | Vergleichsaussagen überzeichnet | Deltas im Bericht benennen |
| **AB-05** | R02: S3 ist der zweite fachliche Schritt; formal FAIL nach gescheitertem Retry; Q-01-Fehlleistungen | Profil „Dialogische Messregeln“ | mittel | Fehlklassifikation | Bezeichnung und Q-01 präzisieren |
| **AB-06** | R04 ist kein Holdout; R04-Orakel ohne Can. 1078 §1 und 1126 | Index-Skill Z. 24; §4 | mittel | Bewertung von S3 unvollständig | Fachperson prüft das Orakel vor jeder Wiederverwendung |
| **AB-07** | Orakel ohne archivierte Abrufbelege; QE-Abgleich unmöglich | Q82-04 („zwingend vor formaler Bewertung“) | mittel | Fachurteile nur vorläufig | Vor formaler Abnahme Quellen archivieren oder durch Fachperson bestätigen |
| **AB-08** | Regex-Timeouts verursachen 19,5 % der CIC-Toolaufrufe als Fehler; die Hinweise in Skill und Beschreibung haben sie nicht verhindert | §2, 51 Zeichen exakt | gering | Laufzeit, leere Antwort in R02 | Keine jetzt; Kandidat bei künftiger Core-Revision |
| **AB-09** | Gesamtsumme Pipezeit um 0,7 ms falsch | §2 | gering | keine | Korrigieren auf 286036.2 ms |
| **AB-10** | Handreichung schweigt zum fehlenden Weiterarbeiten nach technischer Unvollständigkeit | §7 | mittel | Nutzer warten auf angekündigte Recherche bzw. wiederholen nicht | Ein Satz in §3 (v1.0.1) |
| **AB-11** | Fehler trotz geliefertem Originaltext sind der zweite Hauptengpass | §5 | hoch | Keine technische Lösung; Normauskünfte bleiben prüfpflichtig | Kein Entwicklungsauftrag; Nutzungsregel (Handreichung §5) beibehalten |

## 10. Empfehlung an den PO

1. **Abschlussbilanz bestätigen**, mit den Präzisierungen AB-02, AB-04, AB-05, AB-06 und AB-09. Die Versuchsreihe ist beendet. AP8.2 ist **nicht formal abgenommen**.
2. **Freeze beibehalten.** Kein gesonderter Änderungsbedarf. `search_knowledge_files` wird nicht freigegeben.
3. **Sammlungsbeschreibung zurückbauen** (AB-03). Alternativ kann sie belassen werden, dann aber ausdrücklich als wirkungslos und als Konfigurationsdelta dokumentiert.
4. **Handreichung:** Ergänzung nach §7 als v1.0.1 beschließen, oder v1.0.0 ausdrücklich unverändert lassen. Der Einschub in §3 ist empfohlen, der in §5 optional.
5. **Offen bleiben:** die formale Abnahme (Korpus, Orakel, Prüfer nicht fixiert; Q-02 formal FAIL), G-03, DRS:KI (N-04), T-01 bis T-08 sowie die Schutzfälle, RANF-08 und AP8.4. Keine Produktivfreigabe, kein Merge nach main.
6. **Nächste PO-Entscheidung, keine Entwicklung:** zuerst G-03 klären, weil es Voraussetzung jedes weiteren Tests mit realen Texten ist. Danach entscheiden:
   - **(a)** formale Abnahme vorbereiten, mit Korpus und quellenbelegten Orakeln vor jedem Messlauf; oder
   - **(b)** den Einsatzzweck für Normauskünfte auf Orientierung beschränken, im Rahmen der Handreichung. Ob das eine Requirements-Änderung erfordert, entscheidet der PO. Der QE schlägt keine Schwellen vor.

## 11. Grenzen dieses Gutachtens

Dokumenten-, Code- und Rechenprüfung mit eigenem Offline-Lauf. Keine Live-Läufe, keine Rohantworten oder Rohpayloads, keine Prüfung der installierten Instanz. Fachliche Einschätzungen in §4 sind wegen gesperrter amtlicher Quellen unverifiziertes QE-Fachwissen, keine formaljuristische Prüfung. Die Arithmetik in §2 stützt Parameterschlüsse (Seite 1, kein `count=200`), ersetzt aber keine Rohargumente.