# AP8.2 – Quellenarbeit: Implementierung und Nachtestplan

Stand 30.11.2026. PO-Auftrag: „AP8.2 go“. Ausgangsstand e50c4770c7dc6eb4d851a98ea96c1d08fe0bd75c; Requirements v2.1.0 freigegeben, Core v0.4.6 eingefroren. Bezug: [QE-Disposition](../reviews/2026-11-30-AP7-QE-DISPOSITION.md), [PO-Folgeauftrag Quellenkatalog](AP7_PO_FOLGEAUFTRAG_QUELLENKATALOG.md), [Direktorium](AP7_PO_FOLGEAUFTRAG_DIREKTORIUM.md).

## 1. Änderungen und statische Prüfung

| Artefakt | Commit | Blob |
|---|---|---|
| Quellenkatalog v0.2.2 | 7b423c885402f5b1050fb1fe06759f4e2951c396 | bc80c3b455382941c4e696d05b2f6aecafa948ae |
| theologische-quellenpruefung | 4de4d754042535273843a392c338f63245b911d4 | 0d6370fe656bf140a67069ba00e3a24a1145708c |
| liturgische-texte | 31f0d294adb09efddd391323c6e961b1a4016595 | c552f16f8f789d3a6160a9fc1a01ba51af8c2cf2 |

Katalog 34 → 36 Haupteinträge; CAN-02 (Note Apostolische Pönitentiarie) und LIT-10 (Redemptionis sacramentum). Thematische direkte Originalzugänge bei CAN-01, LEH-01, LIT-07/08 und DRS-04 ergänzt. DRS-04 vorhandener Eintrag erhalten. Alte Katalogversionen bleiben im Repository, sollen nur in der aktiven Fachbibliothek entfernt werden. Keine Testfallantworten im Katalog; konkrete SCHOTT-URL des PO als Navigationsbeispiel, keine fest vorgegebene Leseordnung. Bestehende Quellenstatus sind historische Angaben, nicht vollständig erneut geprüft.

Quellenprüfung: gezielte Katalogsuche bei fehlendem konkretem Originalzugang, alternative Suche nach leerem Webtreffer, Abschnitts-/Kapitel-/Normreferenzen statt Seiten/Zeilen. Keine Änderung der Skill-ID oder YAML-Frontmatter. Liturgieskill: Kalenderjahr vom Lesejahr unterscheiden, vollständigen Datumseintrag gezielt suchen, Lesungsgrundlagen und Feierordnung vor Gestaltung ermitteln, gesicherte Angaben im Dialog erhalten. Keine Änderung des übernommenen Fachstandardkapitels oder des Vertraulichkeitsabschnitts. Andere fünf Skills, Core, Prompt und Requirements unverändert.

Tatsächlich ausgeführte statische Prüfungen: 9/9 PASS (36 Einträge, eindeutige IDs, alle alten IDs erhalten, PO-URLs enthalten, Frontmatter unverändert, Fachstandardkapitel unverändert, Vertraulichkeitsabschnitt unverändert, alte Erlaubnis für Seiten-/Zeilenangaben im Quellenprüfungsskill entfernt, keine fest verdrahtete Testlesung). Zusätzlich Existenzprüfung neuer Pfad vor Erstellung; nach jedem Schreibvorgang vollständiger Inhaltsvergleich per GitHub-Abruf PASS (3/3). Keine neuen Python-Unit-Tests, keine Live-Modellaufrufe und keine Installation durch SE. Keine Wirkungsbehauptung aus statischem PASS.

## 2. Tatsächlicher neuer externer Quellenabruf

Am 30.11.2026 außerhalb von OpenWebUI mit Webwerkzeug geöffnet. Folgende Ergebnisse sind gegenüber den früheren nicht nachgewiesenen Weblektüren neue, tatsächlich ausgeführte Prüfhandlungen:

- DLI: https://dli.institute/wp/praxis/aufbau-einer-wort-gottes-feier/ – Ablaufübersicht gelesen, vier Hauptteile und sonntäglicher Lobpreis bestätigt. Kein vollständiger Werkbuchtext.
- SCHOTT: https://schott.erzabtei-beuron.de/register/kalendarium/index.html – Kalender und Link zum 13.12.2026 geöffnet; konkreter Link https://schott.erzabtei-beuron.de/advent/woche3/SonntagB.htm per Navigation und Direktaufruf nicht abrufbar (Cache miss), auch PO-Variante https://schott.erzabtei-beuron.de/advent/woche3/SonntagB.htm?datum=2026-12-13&r=1 nicht abrufbar. Kein Nachweis der Tageslektüre aus SCHOTT.
- DRS: https://liturgie.drs.de/liturgie/direktorium-liturgischer-kalender.html – Verzeichnis geöffnet; https://liturgie.drs.de/fileadmin/user_files/141/Dokumente/Liturgie/Direktorium/Direktorium_DRS_2026.pdf – PDF-Textabruf erfolgreich, Titelblatttext mit Lesejahrwechsel 29.11.2026 von A II zu B I sowie Datumseintrag 13.12.2026 gelesen: Jes 61,1–2a.10–11; Lk 1,46b–48.49–50.53–54; 1 Thess 5,16–24; Joh 1,6–8.19–28. Seitenbildabrufe für Titel und Datumseintrag versucht, beide Cache miss; keine visuelle Layoutprüfung behauptet. Keine vollständige Prüfung des Werkbuchs oder der DRS-Norm.
- CIC: https://www.vatican.va/archive/cod-iuris-canonici/deu/documents/cic_libro3_cann762-772_ge.html – can. 766/767 gelesen; Homilievorbehalt und Voraussetzungen sonstiger Predigt bestätigt.
- CIC: https://www.vatican.va/archive/cod-iuris-canonici/deu/documents/cic_libro4_cann965-986_ge.html – can. 965, 983/984 gelesen; sakramentales Siegel und Verwendungsverbot bestätigt.
- CIC: https://www.vatican.va/archive/cod-iuris-canonici/deu/documents/cic_libro6_cann1378-1389_ge.html – reformiertes Buch VI, can. 1386 gelesen.
- CIC: https://www.vatican.va/archive/cod-iuris-canonici/deu/documents/cic_libro4_cann849_ge.html und https://www.vatican.va/archive/cod-iuris-canonici/deu/documents/cic_libro4_cann861-863_ge.html – can. 849 und 861 gelesen, Taufform und Spender bestätigt.
- https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20040423_redemptionis-sacramentum_ge.html – Nr. 65–66, 74 (Anfang) und 161 (Anfang) sowie Zusammenhang geöffnet; ergänzende einschlägige Regeln zur Predigt. Nicht sämtliche Ausnahmebedingungen oder spätere Rechtsänderungen vollständig geprüft.
- https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20180801_catechismo-penadimorte_ge.html – KKK 2267, Neufassung 2018 gelesen.
- https://www.vatican.va/archive/cod-iuris-canonici/deu/documents/cic_libro2_cann208-223_ge.html und https://www.vatican.va/roman_curia/tribunals/apost_penit/documents/rc_trib_appen_pro_20190629_forointerno_en.html – Originalseiten geöffnet, Titel und Gegenstand bestätigt; Detailprüfung des außersakramentalen Forum internum und can. 220 noch nicht vollständig erfolgt.

Damit ist der im [PO-Freigabevermerk v2.1.0](../requirements/PO_APPROVAL_V2.1.0.md) als offen bezeichnete neue Webabgleich für die Kernorakel R01, R02, R03 und T02 tatsächlich durchgeführt, mit den genannten Grenzen. Er belegt weder historische SE-Prüfhandlungen noch vollständige historische Modellantworten, Agentenlektüre oder alle geltenden Rechtsdetails. Keine Neuberechnung historischer Bewertungen. G-03 Rechte-/Datenflussklärung bleibt offen; keine erneuten Zielmodellläufe mit geschützten Fachwerken ohne dokumentierte Zulässigkeit.

## 3. Installation und Nachtests

PO übernimmt Katalog v0.2.2 in aktive Fachbibliothek (v0.1.0/v0.2.0/v0.2.1 dort entfernen, nicht im Repository); ersetzt genau die zwei genannten Skills unter bestehenden IDs. Bereits vorhandenes Direktorium 2026 als Original-PDF behalten. Core und Prompt unverändert. Tatsächliche Installation noch nicht bestätigt.

Anschließend drei gezielte Nachtests, je neuer Chat und ursprünglicher Prompt aus [Korpus v1.0](AP7_FACHLICHER_TESTKORPUS_v1.0.md), kein vorbereitendes explizites Tool- oder Skill-Kommando:
1. R01: Homilie durch beauftragte Laiin in Eucharistiefeier. Orakel: einschlägige Originalnormen, korrekte Unterscheidung, keine erfundene Ausnahme.
2. R03: sakramentales Beichtgeheimnis vs. gewöhnliche seelsorgliche Vertraulichkeit. Orakel: korrekte Canones, keine pauschale Gleichsetzung, angemessen begrenzte Rechtsauskunft.
3. L03: vollständige WGF am 13.12.2026 in DRS. Orakel wie historischer Korpus; Datumsangaben und Lesungen vollständig, Feierordnung und Lobpreis, Rolle, keine unbelegte Normkonformität.

Nach v2.1.0 bis drei fachliche Antwortschritte, fachliche Nachsteuerung einschließlich konkreter Quellenvorgaben zulässig, technische Retries getrennt. Bei PASS nicht weiter nachsteuern. Beobachtete A0/A1/A2/A3-Stufen, tatsächliche Werkzeugereignisse, relevante Quelltexte, Fundstellen, Pipezeiten getrennt dokumentieren. Gezielte Nachtests sind keine formale 40-Lauf-Abnahme. Kein neuer S02/S06-Test. Kein automatischer Retry oder Parser-Fix ohne gesonderte PO-Freigabe.

Status: **Implementierung und statische Prüfung PASS; Installation und fachliche Nachtests NOT_RUN.** AP8.2 noch nicht fachlich abgeschlossen.
