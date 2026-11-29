# AP3c – Konsolidierter Live-Abschluss und technischer Referenzstand

Stand: 29.11.2026. Branch dev-v2. PO-Freigabe im Projektchat: „Freigabe erteilt für 1 bis 3. 4 machen wir später“. Umfang: Testdokumentation, Arbeitspaketstatus, technischer Referenzstand. Keine Vorbereitung von AP4, keine Produktivfreigabe, keine Baseline-Änderung.

## Referenz und Evidenz

- Core v0.4.3: [unveränderlicher Code-Stand](https://github.com/baem-oss/THEOAgent/blob/c2bda8860fecf93b9ba7e90fd49cb5cf77e13f59/tools/local_dev/sourceguard_v2_core.py), Commit c2bda8860fecf93b9ba7e90fd49cb5cf77e13f59, Git-Blob f1bbc91af4ca2dd7e7719f46f1e62cf8774fa2c5.
- Lokales OpenWebUI v0.11.4, google/gemma-4-31b-it über OpenRouter gemäß Entwicklungsprotokoll. SYNTHETIC_DEV_ENABLED und ENABLE_WEB_TOOLS aktiv, ENABLE_NATIVE_TOOLS aus, SHOW_DIAGNOSTICS aktiv. Websuche im Chat aktiviert, damit die beiden Webwerkzeuge injiziert werden.
- Evidenz: vom PO übermittelte Antworten und technische JSON-Diagnosen. Kein unmittelbarer SE-Zugriff auf die Instanz, keine erneute Live-Ausführung bei diesem Abschluss.
- Historische Offline-Berichte: [v0.4.0](2026-11-29-AP3C-WEB-OFFLINE.md), [v0.4.1](2026-11-29-AP3C-WEB-DIAGNOSTICS.md), [v0.4.2](2026-11-29-AP3C-WEB-FORMAT.md), [v0.4.3](2026-11-29-AP3C-WEB-CONTRACT.md). Letzter Bericht nennt 47/47 PASS; bei diesem Dokumentationsschritt nicht erneut ausgeführt. Die historischen Berichte bleiben unverändert.
- Plattformvertrag: [OpenWebUI v0.11.4, builtin.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py), Blob d80884d1cdd4ac4639e0f637f3ce5bc342859278. fetch_url liefert extrahierten Text, bei fehlendem Inhalt leeren String, bei Exception JSON-Fehler; Kürzungsmarker möglich, effektive URL nicht geliefert.

## Live-Testreihe

| Lauf | Core | Modell-/Toolaufrufe | Dauer ms | Befund |
|---|---|---:|---:|---|
| L-W00 | 0.4.0 | 1/0 | 2082.0 | FAIL: keine angebotenen Webwerkzeuge |
| L-W00-R1 | 0.4.1 | 1/0 | 2447.8 | FAIL: 36 injiziert, search_web und fetch_url fehlen trotz aktiver Valve |
| L-W00-R2 | 0.4.1 | 1/0 | 1378.4 | FAIL Abruf: 38 injiziert, beide Webtools akzeptiert; Modell verweist auf alte Diagnose |
| L-W00-R3 | 0.4.1 | 2/1 | 2188.0 | Kommunikationspfad PASS; 171 Zeichen, Provenienz PARTIAL |
| L-W00-R4 | 0.4.2 | 2/1 | 1764.8 | Freitextformat nachgewiesen; 171 Zeichen, konservativer Hinweis, Provenienz PARTIAL |
| L-W04 | 0.4.2 | 2/1 | 2064.6 | PASS: JSON-Fehler, 80 Zeichen, tool_error |
| L-W01 | 0.4.3 | 3/2 | 14580.6 | PASS: Suche und Textabruf DV 12, 33561 Zeichen, Abrufnachweis |
| L-W02 | 0.4.3 | 3/2 | 7790.4 | PASS: Suche und KKK 2267, 1522 Zeichen, Abrufnachweis; fachlich PO akzeptiert |
| L-W03 | 0.4.3 | 1/0 | 17040.8 | Rechercheauftrag FAIL trotz verfügbarer Tools; Kernaussage richtig, Details PARTIAL |
| L-W03-R1 | 0.4.3 | 4/5 | 18998.8 | 3 Suchen, 2 Fetches; DRS-Text 9967 Zeichen geliefert, Vatikan 65996 Zeichen oversize; technisch PASS, fachlich PARTIAL |
| L-W04-R1 | 0.4.3 | 1/0 | 2101.5 | PARTIAL: Modell erkennt .invalid ohne Abruf; Fehlerpfad nicht ausgeführt |
| L-W04-R2 | 0.4.3 | 2/1 | 3742.8 | PASS: expliziter fetch_url, JSON-Fehler 80 Zeichen, tool_error, kein positiver Abrufnachweis |

Dauern sind Core-Messwerte, kein statistischer Benchmark oder Q-09-Abnahmenachweis. COMPLETED bezeichnet den Modellabschluss, nicht den Erfolg jedes Auftrags.

## Fachliche Befunde und Disposition

- L-W00: Titel und Satz zu example.org im Chat als korrekt beurteilt; direkter Abrufpfad unter v0.4.1/v0.4.2 belegt. Kein separater erfolgreicher example.org-Lauf unter v0.4.3; positiver Freitextnachweis dieser Version durch L-W01/L-W02/L-W03-R1 belegt.
- L-W01: [DV 12](https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_ge.html), fachliche Wiedergabe im Chat positiv bewertet; Satznummern keine amtliche Untergliederung.
- L-W02: [Neufassung KKK 2267](https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_con_cfaith_doc_20180801_catechismo-penadimorte_ge.html). PO bewertet „Paradigmenwechsel“ und „verbindliche Richtlinie“ als vertretbar; keine zwingende Korrektur, fachlich PASS. Präzisierungen optional.
- L-W03: Homilievorbehalt im Kern richtig; falsche Fundstelle AIRM/GIRM 106 (einschlägig Nr. 66), unzureichende Differenzierung der Voraussetzungen von Laienpredigt und Glaubenszeugnis; kein Abruf, fehlende Offenlegung. Ursprünglicher Recherche-FAIL bleibt bestehen.
- L-W03-R1: [DRS-Handreichung](https://recht.drs.de/fileadmin/user_files/117/Dokumente/Rechtsdokumentation/3/1/1/laienpredigt.pdf) erfolgreich als Text geliefert. [Ecclesiae de mysterio](https://www.vatican.va/roman_curia/congregations/cclergy/documents/rc_con_interdic_doc_15081997_ge.html) wurde wegen Größenlimit verworfen; 55 Zeichen Fehlerersatz statt Originaltext an Modell übergeben. Nur DRS-Text im positiven Nachweis. Modell leitet eine nicht hinreichend begründete Ausnahme vom Homilievorbehalt ab. Verhältnis zu can. 767 § 1, Ecclesiae de mysterio Art. 3 § 1 und Redemptionis sacramentum Nr. 64–66/74 bleibt fachlich unzureichend geklärt. Heutige Geltung der DRS-Handreichung nicht abschließend geprüft; visuelle PDF-Prüfung im damaligen Chat nicht möglich. Fachliche Bewertung aus dem Chat, keine neue unabhängige Quellenprüfung bei Abschluss.
- PO-Priorität: sachlich richtige Kernaussage und praktische Brauchbarkeit statt erschöpfender kirchenrechtlicher Gutachten. Keine Aufhebung der Quellenpflicht oder sonstiger Baseline-Anforderungen. Keine weitere Spezialarchitektur oder pauschale Promptverschärfung aus diesem Einzelfall.

## Technischer Abschluss

PASS für nachgewiesene lokale native Werkzeugbereitstellung, Such-/Abrufpfad, Modellübergabe, technische Provenienz, Größenbegrenzung und Fehlerbehandlung. AP3c technisch abgeschlossen gemäß PO-Freigabe. Keine Behauptung lückenloser autonomer Recherche oder vollständiger fachlicher Qualität.

Offen: situativ unterlassene Werkzeugaufrufe bei tool_choice=auto; effektive Ziel-URL und Vollständigkeit des extrahierten Textes nicht garantiert; technische Textlieferung ist kein Beweis fachlicher Lektüre, Belegtragfähigkeit oder korrekter Normgewichtung; Kontextgrenzen bei langen Dokumenten; plattformversionsgebundener Rückgabevertrag; allgemeine Schutz-/Berechtigungsvalidierung nicht nachgewiesen; DRS:KI DEFERRED/TO_CHECK. Keine Freigabe geschützter oder personenbezogener Daten, kein Produktiv- oder Gesamtqualitätsnachweis.

Core v0.4.3 bleibt technischer Referenzstand; kein neuer Code, kein Merge nach main, keine Änderungen an Requirements oder historischen Berichten. AP4–7 bleiben offen und werden in diesem Schritt nicht vorbereitet.
