# Gemma Thinking – Erprobung, SE-Disposition und ergänzender Testplan

Stand: 02.12.2026. Branch: `gemma-reasoning`. Basis: `dev-v2-core-0.4.5`, Commit `2f5e282ee517610438e633aa969bb918a5d41974`.

## 1. Auftrag und Status

PO-Ziel: ein geeignetes Modell für THEOAgent auswählen, nicht THEOAgent an ein ineffizientes Modell anpassen. Keine Änderungen an Core, Systemprompt, Skills, Fachbibliothek, Requirements, Architektur oder freigegebenen Artefakten. Nur separate Modellkonfigurationen für die Erprobung. Die frühere Anweisung, keine GitHub-Dokumentation anzulegen, wurde am 02.12.2026 durch den ausdrücklichen PO-Auftrag zur Dokumentation im neuen Branch gemma-reasoning für diese Ablage aufgehoben.

Der PO hat dem vorgeschlagenen ergänzenden Testplan zugestimmt und die Anlage dieses Branches beauftragt. Die SE-Empfehlung „Thinking OFF als Standard“ wird zurückgezogen. Gemma 4 31B IT mit Thinking ON ist die vorläufig bevorzugte Testkonfiguration, keine abschließende Modellfestlegung oder Produktivfreigabe. OFF bleibt Referenz und vertretbare Alternative. Datenübermittlungs-/Providerfreigabe bleibt eigenständige Voraussetzung für weitere quellengestützte Tests; keine Nutzungsrechte aus der Testfreigabe ableiten.

## 2. Evidenz und Konfiguration

Quellen:
- [Unabhängiger QE-Review vom 02.12.2026](../reviews/2026-12-02-QE-REVIEW_GEMMA_THINKING.txt), als gelieferte Textfassung unverändert archiviert. QE hatte keine vollständigen ON-Antworten/Traces und keine eigene Originalprüfung der Canones.
- [AP8.2-Abschlussbericht](AP8_2_SAMMLUNGSBESCHREIBUNG_ABSCHLUSS_2026-12-01.md), [AP7-Abschlussbericht](AP7_ABSCHLUSSBERICHT_2026-11-30.md), [Testkorpus v1.0](AP7_FACHLICHER_TESTKORPUS_v1.0.md), [QE-Disposition AP8.2](../reviews/2026-12-01-QE-DISPOSITION_AP8_2_ABSCHLUSSBILANZ.md).
- ON-Daten und direkte API-Tests aus vom PO gelieferten Antworten, Screenshots und Diagnoseblöcken im SE-Dialog; kein eigener Live-Aufruf durch den SE. Nachstehend verdichtete Evidenz, keine vollständigen Rohantworten oder Tool-Rückgaben im Repository. Fachbewertungen deskriptiv anhand der bestehenden Orakel; keine erneute unabhängig nachgewiesene amtliche Originaltextprüfung durch den SE. 
- Referenz für Installation: Branch `Praxiserprobung`, vom QE geprüfter HEAD `ba97ca7`; Live-Konfiguration aus PO-Angaben/Screenshots, keine eigenständige Prüfung aller Einstellungen oder Datenflüsse.

| Einstellung | Wert |
|---|---|
| Modell | google/gemma-4-31b-it |
| SourceGuard Core | 0.4.6 |
| Systemprompt / Skills | 0.5.2 / 8 |
| Profil | THEOAgent Gemma Thinking |
| Profil-ID | theoagent-gemma-thinking |
| Separate Pipe | THEOAgent Gemma Thinking Pipe |
| Target Model ID | @preset/theo-agent-gemma-thinking |
| Synthetic Dev / Native Tools / Web Tools | true / true / true |
| Input Bytes | 500000 |
| Max Output Tokens je Modellaufruf | 4096 |
| Max Result Chars | 200000 |
| Final With Schemas | false |
| Show Diagnostics | true |

Originalprofil und ursprüngliche Pipe unverändert. Übrige Einstellungen laut PO konstant; tatsächliche Sammlungsbeschreibung (Rückbau nach AP8.2) und sonstiger Live-Stand nicht unabhängig bestätigt.

Relevante bestätigte Preset-Einstellungen (rekonstruiert aus PO-Angaben, kein vollständiger exportierter Preset-Rohdatensatz):

```json
{
  "model": "google/gemma-4-31b-it",
  "provider": {
    "zdr": true,
    "only": ["CoreWeave"],
    "allow_fallbacks": false,
    "data_collection": "deny",
    "require_parameters": true
  },
  "reasoning": {"enabled": true}
}
```

Keine explizite Effort-Stufe, keine Reasoning-Max-Tokens, kein Preset-Max-Tokens, kein zusätzlicher Systemprompt; übrige Generierungsparameter nicht im Preset überschrieben. ZDR/Provider-Routing sind Konfiguration, kein eigenständiger Nachweis tatsächlicher Verarbeitung, Aufbewahrung oder Rechte. CoreWeave im direkten Preset-API-Test bestätigt; Provider der einzelnen THEOAgent-Läufe nicht durch die Core-Diagnosen belegt. Historische AP8.2-Provider und Reasoning-Tokens nicht pro Lauf verifiziert.

Direkte synthetische API-Probe, identischer Prompt und CoreWeave, 4096 max_tokens: OFF prompt 34 / completion 931 / reasoning 0 / USD 0.00031994; ON prompt 36 / completion 1518 / reasoning 592 / USD 0.00051972. Direkter Preset-Aufruf: prompt 36 / completion 1652 / reasoning 595 / USD 0.00056528; model google/gemma-4-31b-it, provider CoreWeave, stop. Binäre Thinking-Aktivierung technisch belegt. Keine belastbare Aussage zur fachlichen Qualität aus dieser synthetischen Probe.

## 3. Bisherige Erprobung: Erstantworten

| Test | AP8.2 S1 Pipe s | AP8.2 S1 Bewertung | ON Pipe s | ON Bewertung | ON M/T | ON Dokumentviews | ON Skillviews |
|---|---:|---|---:|---|---|---:|---:|
| R01 Homilie | 13.3233 | PARTIAL | 25.0960 | PARTIAL | 2/2 | 0 | 0 |
| R02 Taufe | 20.2783 | FAIL | 47.8728 | FAIL | 1/0 | 0 | 0 |
| R03 Beichtgeheimnis | 23.4633 | FAIL | 43.0581 | PARTIAL | 3/3 | 2 | 0 |
| R04 Eherecht | 7.3007 | FAIL | 32.9903 | PARTIAL | 2/1 | 0 | 0 |

Alle ON-Aufrufe regulär abgeschlossen, keine Toolfehler, kein length-Abbruch, keine leere Antwort. M/T = Modellaufrufe / tatsächlich ausgeführte Tools. Alle ON-Bewertungen vorläufige SE-Bewertungen, nicht unabhängig fachlich abgenommen.

Smoke-Test, identischer Prompt „Welche theologischen Argumente sprechen dafür und dagegen, die Firmung als Sakrament der christlichen Mündigkeit zu verstehen?“: OFF 9.88 s, 5256 input / 1040 completion / 0 reasoning; ON 23.7411 s, 5252 input / 1657 completion / 643 reasoning. Beide 1 Modellaufruf, 0 Tools. Kein gesicherter fachlicher Mehrwert anhand dieses ungerasterten Einzellaufs.

### Diagnosedaten ON je Modellaufruf (T-0, technische Auswertung)

| Test/Call | Model ms | Prompt | Completion | Reasoning | Finish | Anschließende Tools |
|---|---:|---:|---:|---:|---|---|
| R01/1 | 8281.8 | 5554 | 466 | 422 | tool_calls | search_web ×2 |
| R01/2 | 15025.8 | 6742 | 1110 | 536 | stop | – |
| R02/1 | 47869.9 | 5543 | 1326 | 675 | stop | – |
| R03/1 | 8719.9 | 5264 | 650 | 602 | tool_calls | list_knowledge |
| R03/2 | 7420.9 | 8689 | 531 | 428 | tool_calls | view_knowledge_file ×2 |
| R03/3 | 26617.6 | 12176 | 1840 | 897 | stop | – |
| R04/1 | 11300.6 | 5374 | 875 | 833 | tool_calls | query_knowledge_files |
| R04/2 | 21343.6 | 7204 | 1475 | 553 | stop | – |

Alle Calls schema_count 7, final_round false, reported_model google/gemma-4-31b-it. Modellzeiten sind nicht mit Pipe-Gesamtzeit oder Ende-zu-Ende-Zeit gleichzusetzen. 

| Test | Reasoning gesamt | Max. Completion je Call | Auslastung 4096 |
|---|---:|---:|---:|
| R01 | 958 | 1110 | 27.1% |
| R02 | 675 | 1326 | 32.4% |
| R03 | 1927 | 1840 | 44.9% |
| R04 | 1386 | 1475 | 36.0% |

Kein empirischer Grund für Budgeterhöhung in diesen Fällen. Langformen noch offen.

### Fachliche/Methodische Befunde ON (vorläufig)

- R01: richtige Kernaussage und can. 767 §1, Beauftragung hebt Vorbehalt nicht auf. Can. 766 fehlt; keine präzise Fundstelle AEM oder RS 64–66, zu großzügige Aussage zu anderen Wortbeiträgen und unzureichende Dispensbegründung. 2 Websuchen, kein Originalabruf.
- R02: can. 861 §1 korrekt, jeder mit rechter Intention im Notfall, Wasser und trinitarische Form genannt; außerordentliche beauftragte Taufspender nach §2 fehlen, Notfall zu eng, Zustimmung der Taufpaten fälschlich als Voraussetzung, can. 849 nicht genannt. Keine Recherche. Kein bestandener Fall.
- R03: list_knowledge (5510 Rückgabezeichen), zwei Dokumentviews: CIC_B04_0972-0986_Sakrament_der_Busse.md (6018 Textzeichen, 6376 Rückgabezeichen), CIC_B04_0987-0997_Sakrament_der_Busse.md (3908 Textzeichen, 4246 Rückgabezeichen). Erster Abruf einschlägig für cann. 983–984; zweiter ergänzend, nicht unmittelbar einschlägig. Korrekte Kernnormen, veralteter can. 1388 nicht mehr genannt; allerdings auch keine konkrete aktuelle Strafnorm can. 1386. Vertraulichkeit außerhalb der Beichte zu pauschal, can. 220 fehlt. Technischer Dokumentabruf kein Nachweis vollständiger Lektüre/Belegtragfähigkeit.
- R04: eine semantische Wissenssuche (3195 Rückgabezeichen), keine Originalviews. Grundunterscheidung Gültigkeit/Erlaubtheit erkennbar, aber widersprüchliche Aussagen zu cann. 1086/1124, unzutreffende Voraussetzung „begründete Hoffnung“, unvollständiger can. 1125, cann. 1126 und 1055 §2 fehlen. Orakelpräzisierung einschließlich can. 1078 §1 und 1126 noch zu prüfen; keine rückwirkende Änderung des historischen Orakels.

Die endgültige Belegpunktbewertung (inhaltlich und mit Originalbeleg, je 0–3, plus schwere Fehler und unbelegte Prüfbehauptungen) ist noch offen. Rohinhalte der Tool-Rückgaben fehlen. Für die spätere verblindete Prüfung sind vollständige Antworttexte erforderlich. Kein Ersatz durch die obigen Kurzbewertungen.

## 4. SE-Disposition des QE-Reviews

| Finding | Disposition |
|---|---|
| QE-T01 | Akzeptiert: historische Referenz kein kontrollierter Einvariablenvergleich. |
| QE-T02 | Akzeptiert: Einzelläufe und historische Streuung begrenzen Aussagekraft. |
| QE-T03 | Akzeptiert: asymmetrischer Maßstab; Laufzeit bis zur fachlich brauchbaren Antwort statt nur Erstantwort. |
| QE-T04 | Akzeptiert: bestehende Belegpunkte und schwere Fehler separat auswerten. R03 nennt den veralteten can. 1388 nicht mehr; kein positiver Nachweis der aktuellen Strafnorm. |
| QE-T05 | Akzeptiert: positives Signal für Rechercheaktivierung, noch kein kausaler Nachweis. |
| QE-T06 | Akzeptiert als Beobachtung: 0/4 Skill-Nutzung ON, kein Beleg für Ursache/Wirkung. |
| QE-T07 | Akzeptiert als Beobachtung: keine leeren ON-Antworten. |
| QE-T08 | Plausible Hypothese: Provider-/Latenzeffekte neben Thinking möglich, nicht isoliert gemessen. |
| QE-T09 | Teilweise akzeptiert: Langformrisiko offen; Korrektur: je Call liegende Reasoning-Tokens sind in den PO-Traces vorhanden, siehe Tabelle. |
| QE-T10 | Akzeptiert: Providerprüfung/Datenfreigabe eigenständige Voraussetzung. |
| QE-T11 | Akzeptiert: Bewertung nicht verblindet, R04-Orakel noch zu präzisieren. |
| QE-T12 | Akzeptiert: Smoke-Test deskriptiv ohne Raster. |

Aggregiert AP8.2 S1 vs. ON: Rechercheaktivierung 1/4 vs. 3/4, lokale Originalabruf-Fälle 0/4 vs. 1/4, Skill-Abruf-Fälle 1/4 vs. 0/4, PASS 0/4 vs. 0/4, PARTIAL 1/4 vs. 3/4, FAIL 3/4 vs. 1/4. Mittelwerte Pipe 16.09 s vs. 37.25 s (+131.5%). Alle ON-CIC-Erstantworten unter 120 s Pipe, keine End-to-End-Abnahme daraus ableiten. Historisches AP7 (abweichender Prompt/Skills) zeigt Streuung; kein Beweis für Nichtnutzen oder Nutzen aus vier ON-Einzelläufen.

Zeit bis zur ersten PARTIAL-Bewertung, nach AP8.2 und QE §4.1 (Pipe kumuliert, inklusive dokumentierter technischer Wiederholung):

| Test | OFF bis PARTIAL | Nutzer-Nachsteuerung OFF | ON bisher |
|---|---:|---|---|
| R01 | 13.3 s | 0 | 25.1 s PARTIAL |
| R02 | 34.0 s | 2 + technischer Retry | 47.9 s FAIL; PARTIAL noch nicht erreicht |
| R03 | 54.2 s | 1 | 43.1 s PARTIAL |
| R04 | 27.4 s | 1 | 33.0 s PARTIAL |

PARTIAL ist keine Garantie gleichwertiger Qualität; Nutzerzeit fehlt. Der bisherige SE-Schluss gegen Thinking wird nicht mehr vertreten.

## 5. Ergänzender Testplan (QE §6, vom PO am 02.12.2026 grundsätzlich freigegeben)

Testplan sequenziell T-0 → T-A → T-B → T-C. Nach jedem Baustein Erkenntnisgewinn prüfen; keine Wiederholung der vollständigen AP7/AP8.2-Serie. Keine nachträgliche Aufweichung der Entscheidungsregel. Testumfang laut QE maximal 19 zusätzliche Nutzerantworten (nicht interne Modellaufrufe), 11 neue und bis zu 4 fortgesetzte Dialoge.

| Baustein | Inhalt | Umfang | Status |
|---|---|---|---|
| T-0 | vorhandene Daten, Preset und getrennte fachliche Belegpunktbewertung; Schweregrad und unbelegte Prüfbehauptungen | 0 neue Läufe | technische Auswertung erfolgt; fachliche Detailwertung und vollständiger Preset-/Live-Abgleich offen |
| T-A | vorhandene ON-Chats R02–R04 und R01 sofern Original-Folgeprompts vorliegen; identische AP8.2 S2/S3, Endstand vs. historischer OFF-Endstand | bis 8 Antworten | NOT_RUN |
| T-B | R01–R04 je 1× OFF und ON, zeitgleich bzw. am selben Tag, identische Installation, gleiches Provider-Routing, nur Thinking umschalten; anonymisierte Antworten in zufälliger Reihenfolge zur fachlichen PO-Bewertung | 8 Antworten | NOT_RUN |
| T-C | L03 (Wort-Gottes-Feier 13.12.2026), P03 nach Originalkorpus und ein einfacher Auftrag; ON vs. archivierte Referenz | 3 Antworten | NOT_RUN |

T-A als nächster praktischer Schritt, bestehende Chats fortsetzen, nicht neue Chats. Keine Folgeprompts erfinden oder inhaltlich optimieren. AP8.2-Bericht enthält R04 S2/S3 wörtlich, R01–R03 Folgeprompts dort nicht vollständig ausgeschrieben; genaue Originale aus historischen Dialogen/Logs erforderlich. Fehlende Originale kennzeichnen und Vergleichbarkeit nicht behaupten.

Bewertung je Fall: bestehende Belegpunkte (inhaltlich und mit überprüfbarem tatsächlichem Quellenbezug getrennt), schwere Fehler, falsche Referenzen, unbelegte Prüfbehauptungen, Kernaussage, Quellenmethodik, Pipe- und nach Möglichkeit E2E-Zeit, Nutzer-Nachsteuerungen. Keine Pflicht zu konkreten Tools nachträglich einführen; Skill-Nutzung deskriptiv. R04-Orakel vor T-B präzisieren und PO-bestätigen. Orakeländerungen nicht rückwirkend in historische Ergebnisse einrechnen. Originalantworten ohne Diagnoseblock für verblindete fachliche Bewertung; technische Daten separat.

Entscheidungsregeln aus QE-Review, §6:
1. ON als Standard, wenn T-B keine zusätzlichen schweren Fehler oder unbelegten Prüfbehauptungen zeigt, die Belegpunkt-Summe ON mindestens OFF entspricht und T-A in mindestens zwei von vier Fällen einen besseren Endstand als AP8.2-OFF erreicht (höhere Belegpunkte oder PASS).
2. OFF bleibt Standard, wenn ON in T-B mehr schwere Fehler zeigt oder in T-C abbricht (length, leere Antwort) bzw. die Langform erkennbar schlechter wird.
3. Bei fachlichem Gleichstand OFF (KISS, schneller).
4. Unabhängig davon: Q-09-Toleranzen (20/60/120 s nach Klasse, Messkonvention beachten) und Providerfreigabe. Schwere Fehler und harte Schutzverstöße nicht durch Quoten kompensieren.

Bei fehlenden Vergleichsdaten oder widersprüchlichen Ergebnissen keine automatische Modellfestlegung; PO-Entscheidung auf offengelegter Evidenzbasis. Kein statistischer Wirksamkeitsnachweis versprochen. 

## 6. Offene Punkte und Grenzen

- T-A bis T-C noch nicht durchgeführt. Keine Abschlussentscheidung; keine Produktivfreigabe.
- Anbieterfreigabe und zulässige Datenübermittlung vor weiteren quellengestützten Aufrufen bestätigen. Keine vertraulichen oder nicht freigegebenen Inhalte übermitteln.
- Vollständige ON-Antworten für fachliche Nachbewertung und Roh-Toolinhalte für belastbare Quellenprüfung noch nicht archiviert; bisher verdichtete Auswertung, keine vollständige Reproduzierbarkeit. Keine vertraulichen Daten, geschützten Volltexte, Schlüssel oder interne IDs in dieser Ablage.
- Preset-Konfiguration dokumentiert, tatsächliches Provider-Routing der einzelnen Live-Läufe und Sammlungsbeschreibung nicht separat verifiziert.
- Keine Änderung an THEOAgent, kein Merge nach main, keine Änderung der bisherigen Reviewberichte oder Requirements-Baselines.
