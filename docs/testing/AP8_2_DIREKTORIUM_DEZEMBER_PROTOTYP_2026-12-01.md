# AP8.2 – DRS-Direktorium: begrenzter Monatsprototyp

Datum 01.12.2026. PO-GO nach [L03-Nachtest](../../tests/runs/AP8_2/L03_NACHTEST_2026-12-01.md) FAIL/FAIL/FAIL. Ergänzung zur früheren [Direktoriums-Idee](AP7_PO_FOLGEAUFTRAG_DIREKTORIUM.md), begrenzte Änderung der Informationsarchitektur, keine erneute Optimierung von Modellsteuerung, Core oder Skills.

## Hypothese und Umfang

L03/S2 rief Direktorium_DRS_2026.pdf nur mit Offset 0 und 10000 Textzeichen ab, S3 nur grep mit 5761 Rückgabezeichen. Ob relevanter Dezember-Text geliefert wurde, ist nicht nachgewiesen. Der frühere isolierte PDF-Diagnosetest war bei der Lesungsermittlung erfolgreich. Weder generelle Untauglichkeit des PDF noch kausale Wirkung einer Markdown-Aufbereitung ist belegt.

Test: kalendarisch eindeutig benannte kompakte Monatsdatei mit 31 Datumsblöcken, Lesejahr je Tag, Lesungsreferenzen, Farben soweit belegbar, ausgewählte Optionen und Besonderheiten. Keine Volltexte, Nekrologe, vollständigen Stundengebets-/Messbuchrubriken, sämtliche Kehrverse, sämtliche Auswahllesungen oder örtliche Eigenfeiern. Keine vollständige Abschrift oder normative WGF-Ordnung. Das amtliche PDF bleibt Referenz. Kein neuer Index, keine Function, kein Konverter für alle Monate; einmalige redaktionelle Aufbereitung als Machbarkeitsprototyp.

## Tatsächliche Quellenarbeit und Grenzen

Am 01.12.2026 [amtliches Direktorium](https://liturgie.drs.de/fileadmin/user_files/141/Dokumente/Liturgie/Direktorium/Direktorium_DRS_2026.pdf) über Web-PDF-Textabruf gelesen: Titelblatt und Zeittafel 2026/27; Dezember-Datumseinträge 1–31 (PDF-Indizes 188–202, Webtext L6919–7472, ausgewählte Textfenster je Datum). B seit 29.11.2026; Werktagsreihe I im Jahreskreis, nicht die Grundlage für Advents-/Weihnachtstagslesungen. L03-Tagesreferenzen unmittelbar bestätigt. Weihnachtsvarianten am 24./25.12. und Wahlmöglichkeiten am 27.12. separat erhalten. Keine Bibel- oder Gebetsvolltexte übernommen. Nur faktische Kalenderangaben und Referenzen. Datumsüberschriften, Feldstruktur und Auswahl redaktionell.

Vier Web-Seitenbildabrufe (Indizes 2,188,194,203) Cache miss; direkter PDF-Dateidownload fehlgeschlagen. Kein lokaler vollständiger PDF-Text, keine visuelle Prüfung, kein PDF-Hash. Nicht als vollständig originalverifizierte Konvertierung behandeln. Auffälligkeiten: 03.12. Farbe im abgerufenen Text nicht eindeutig; 16.12. AP mit Klammernummer 94 laut Extraktion (auffällig, unverändert mit Prüfhinweis); 24.12. Apg-Referenz aus 13.16–l7.22–25 als 13,16–17.22–25 normalisiert, Originalkontrolle erforderlich. Ausgewählte Besonderheiten redaktionell zusammengefasst. Keine abschließende fachliche Validierung aller Optionen oder Bestimmungen. Tatsächliche Identität des Online-PDF mit PO-installiertem Dokument nicht per Hash geprüft. Für vollständige visuelle Gegenprüfung das konkrete Original-PDF vom PO beziehen.

## Artefakte und tatsächlich ausgeführte Prüfungen

Lokal an PO übergeben (nicht als vollständigen Quellenbestand auf GitHub veröffentlichen):

| Datei | Zeichen | Zeilen | SHA-256 |
|---|---:|---:|---|
| DRS_Direktorium_2026_12_Lesungsreferenzen_v0_1_0.md | 10603 | 155 | 523ec3228cbecebd4319e09c647dfcdae88b0e49af9c5ee2498a24b2d0dad664 |
| DRS_Direktorium_2026_12_Lesungsreferenzen_v0_1_1.md | 8664 | 96 | b61f856c2f76004ea8593f3c62de0efc3b7fa3cf4fb675a60da6c177ebb8daaf |

v0.1.1 ist der einzige vorgesehene Uploadkandidat (9318 UTF-8-Bytes); v0.1.0 nur Zwischenfassung. Kompaktierung der Datumsblöcke auf zwei Textzeilen plus Trennzeile; Feldabkürzungen erklärt. Ziel: unter den beobachteten Standardgrenzen 10000 Zeichen und 100 Zeilen. Python-Prüfung tatsächlich ausgeführt: 31 Datumsüberschriften in korrekter Reihenfolge, jede mit L/AP/Ev, beide Größenlimits eingehalten; L03-Referenzen in v0.1.0 per Assertion geprüft, v0.1.1-Datumseintrag 13.12. nach Kompaktierung kontrolliert. Nicht mit vollständiger inhaltlicher oder unabhängiger visueller Validierung verwechseln. Keine neue Modell-/Integrationstest-Ausführung. Kein Reproduzierbarkeitsanspruch eines allgemeinen Konverters; lokale Einmalaufbereitung.

## Kontrollierter Nachtest

Vor Upload: PO prüft konkrete Original-PDF-Stellen und zulässigen Datenfluss; G-03 offen. Keine stillschweigende Rechtefreigabe aus öffentlichem Onlinezugang. Original-PDF beibehalten, nur v0.1.1 zusätzlich zuweisen, Indexierung abschließen, keine weitere Variante oder neue Skills. Keine Änderung von Core v0.4.6, Gemma, Systemprompt v0.5.2, Quellenkatalog, Requirements oder anderen Wissensbeständen. Konfigurationsdelta dokumentieren. Rückfall: Monatsprototyp aus aktivem Modell-Wissensbestand lösen, PDF bleibt.

Neuer Chat, ursprünglicher L03-Prompt, keine Angabe der Soll-Lesungen oder Dateinamen. S1 separat bewerten: tatsächlicher Abruf der Monatsdatei, relevante Tagesreferenzen, vollständige Übernahme aller vier Stellen, keine unbelegten Verifikationsbehauptungen, Feierordnung und Leitungsrolle separat. Maximal drei fachliche Antwortschritte, fachliche Nachsteuerung gemäß v2.1.0, kein technisches Kommando als Voraussetzung eines Erfolgs. Bei Bedarf separat isolierten Kalenderauftrag in neuem Chat als Diagnosetest durchführen. Vergleich mit ursprünglichem PDF-Nachtest rein deskriptiv; n=1 und geänderter Wissensbestand, keine Kausal- oder allgemeine Qualitätsbehauptung. Insbesondere kann eine richtige Leseordnung allein keinen vollständigen L03-PASS begründen. Historischer L03 FAIL bleibt unverändert.

Status: lokale Artefakterstellung und Strukturprüfung PASS, vollständige visuelle/inhaltliche Validierung ausstehend; Installation und Live-Nachtest NOT_RUN. Keine Erweiterung auf übrige Monate ohne positiven praktischen Befund und PO-Entscheidung. AP8.3 abgeschlossen, AP8.4 nicht beauftragt. AP8.2 gezielte Nachtests dokumentiert, formale Abnahme offen. Keine Produktivfreigabe, kein Merge nach main.
