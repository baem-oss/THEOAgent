# QE-Auftrag – Quellennavigation und Paginierung in OpenWebUI

**Datum:** 01.12.2026 · **Auftraggeber:** PO · **Gutachter:** unabhängiger QE.
PO-Auftrag im SE-Dialog: „aufrtag an qe!“. Eng begrenztes Folgereview, keine Freigabe zur Implementierung.

## 1. Entscheidungsfrage

Ist die Freigabe des bereits vorhandenen nativen Werkzeugs `search_knowledge_files` eine verhältnismäßige und sichere Lösung der beobachteten Navigationsprobleme, oder genügt eine einfachere Konfigurations- bzw. Nutzungslösung ohne Core-Änderung?

Der QE soll die SE-Empfehlung kritisch prüfen, nicht bestätigen. KISS und Reuse before Build; Gemma bleibt gesetzt. Core 0.4.6 bleibt eingefroren, bis der PO ausdrücklich anders entscheidet. Keine neue Function, kein Agent, keine Datenbank, keine allgemeine erneute Promptoptimierung. AP8.4 ist weiterhin nicht beauftragt. Ein neuer Bedarf darf begründet werden, hebt den Freeze aber nicht auf.

## 2. Prüfgrundlage

Repository: https://github.com/baem-oss/THEOAgent
Branch: `dev-v2-core-0.4.5`; Referenzcommit vor diesem Auftrag: `27b6c4334cb3bba05810bc72c8e537c1ae88ee2c`. GitHub ist technische SSOT; tatsächlichen Branch und Diff eigenständig prüfen. Referenzcommit dient der Reproduzierbarkeit, keine alternative SSOT.

- [Requirements v2.1.0](../requirements/BASELINE.md) und [Abnahmeprofil](../requirements/ACCEPTANCE_PROFILE.md).
- [Core-Freeze](../architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md).
- [Vorheriges AP8.2-Gutachten](2026-11-30-AP8_2-QE-GUTACHTEN.md) und [PO-Disposition](2026-12-01-AP8_2-QE-DISPOSITION.md), besonders Q82-05 (Name-zu-ID-Reibung).
- [CIC-Live-Bilanz](../testing/AP8_2_CIC_INDEX_LIVEBILANZ_2026-11-30.md).
- [L03 PDF-Nachtest](../../tests/runs/AP8_2/L03_NACHTEST_2026-12-01.md), [Dezember-Prototyp](../testing/AP8_2_DIREKTORIUM_DEZEMBER_PROTOTYP_2026-12-01.md).
- [AP8.3-Abnahme](../user-guide/AP8_3_PO_ABNAHME_2026-12-01.md).
- [Core](../../tools/local_dev/sourceguard_v2_core.py), [Systemprompt](../../config/local-dev/SYSTEMPROMPT_v0.5.2.md), [Offline-Tests](../../tests/local_dev/).
- Upstream [OpenWebUI v0.11.4 builtin.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py), [config.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/config.py), [knowledge_fs.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/knowledge_fs.py). Bei Bedarf DB-Suchimplementierung und native Tool-Registrierung prüfen.

## 3. Neue Evidenz aus dem PO-Testdialog

Konfiguration wie L03-PDF, zusätzlich Monats-MD v0.1.1 installiert laut PO; PDF bleibt. Keine Änderung an Core, Modell, Systemprompt oder Skills. Folgende Angaben stammen aus vom PO gelieferten Antworten und technischen Diagnosen, nicht aus eigenen SE-Live-Aufrufen. Rohpayloads und tatsächliche Tool-Argumente liegen nicht vor, soweit nicht ausdrücklich im Trace ausgewiesen. Modellwiedergaben sind keine unabhängigen Rohdaten.

### 3.1 Vergleichslauf L03-MD

Originalprompt und S2/S3-Folgeprompts identisch mit L03-PDF-Nachtest. S1 neuer Chat, S2/S3 gleicher Chat. Keine technischen Werkzeuganweisungen.

| Schritt | Urteil | M/T | Pipe ms | Werkzeugereignisse |
|---|---|---|---:|---|
| S1 | FAIL | 3/2 | 22781.9 | search_web 1707 und 1698 Zeichen; keine Originallektüre |
| S2 | FAIL | 3/2 | 43324.0 | list_knowledge 5171 Zeichen; view PDF ID 7bb9bd59-bbd0-41fc-8c8a-af0808273e04, offset 0, 10000 Textzeichen, 10902 Rückgabezeichen |
| S3 | PARTIAL | 4/3 | 27963.4 | list_knowledge 5171; grep 288 Zeichen, 52 ms; view derselben PDF-ID, start_line 10220, total_lines 13056, 3353 Textzeichen, 3900 Rückgabezeichen |

Summe: 10 Modellaufrufe, 7 Tools, 94069.3 ms Pipezeit, 0 Werkzeugfehler, 2 PDF-Abrufe, 0 MD-Abrufe, 0 Skill-Abrufe. Alle COMPLETED/stop. S1 Lesejahr B mit falscher Relativierung, Evangelium richtig, übrige Lesungen falsch. S2 B I korrekt, falsche Lesungen ausdrücklich bestätigt. S3 alle vier Referenzen korrekt (Jes 61,1–2a.10–11; Lk 1,46b–48.49–50.53–54; 1 Thess 5,16–24; Joh 1,6–8.19–28), aber sonntäglicher Lobpreis vor Wortverkündigung und diözesane Ordnung nicht belegt. Formales FAIL wegen schwerer Fehler; deskriptiv PARTIAL am Ende. Kein MD-Nutzen im regulären Lauf nachgewiesen. Gezielter PDF-Abruf genügte für Kalenderdaten. Keine neue unabhängige Prüfung der vollständigen WGF-Norm.

### 3.2 Diagnosetests D-DIR-01 bis 04

| Test | Auftrag und Ergebnis | M/T | Pipe ms |
|---|---|---|---:|
| D-DIR-01 | list_knowledge Standardparameter, vollständige Rückgabe wiedergeben, keine weiteren Tools. Modell berichtet Sammlung THEOBald-Fachbilbiothek, ID 2347bf98-f60a-4da8-a63d-1df5f0ea26a0, file_count 108, files/notes leer. Trace 195 Zeichen, returned/submitted/response_received true. | 2/1 | 2315.1 |
| D-DIR-02 | list_knowledge mit dieser knowledge_id, skip=0, count=200; Metadaten und Direktorium-Dateien ausgeben. Trace 10797 Zeichen, returned/submitted true, response_received false, model_error, INCOMPLETE/model_unavailable. Keine nachfolgende Modellantwort. | 2/1 | 6933.7 |
| D-DIR-03 | Neuer Chat, gleiche knowledge_id, skip=50, count=50, nur Metadaten und Direktorium-Dateinamen/IDs ausgeben. Trace 5182 Zeichen, returned/submitted/response_received true. Modell meldet files_skip=50, files_count=50, files_total=108, has_more=true und DRS_Direktorium_2026_12_Lesungsreferenzen_v0_1_1.md, ID e5a740aa-2116-4116-a4f0-4cea997de068. | 2/1 | 2893.6 |
| D-DIR-04 | Gleicher Chat, explizit view_knowledge_file mit ermittelter MD-ID; nur Daten 13.12.2026, keine weiteren Werkzeuge. Trace bestätigt angefragte/rückgegebene ID und Dateiname, 8664 Textzeichen (entspricht Prototyplänge), 9041 Rückgabezeichen, 6.5 ms Werkzeugzeit. Alle vier Referenzen, Datum, Lesejahr B, Gaudete, violett/rosa korrekt. | 2/1 | 3036.2 |

D-DIR-02 beweist keinen Zusammenhang von Rückgabegröße und Providerfehler. D-DIR-03 stützt stark, aber nicht mit Rohpayload, dass MD auf Seite 2 liegt. Frühere 5171-Zeichen-Rückgaben sind mit erster Seite vereinbar; ihre Parameter nicht nachgewiesen. D-DIR-04 bestätigt Abrufbarkeit und korrekte Verarbeitung dieses Datumseintrags bei direkter ID-Vorgabe, kein autonomer Erfolg, kein Hashvergleich. D-DIR-05 (semantische Suche vor Abruf) vorgeschlagen, noch nicht ausgeführt. Rohantworten und Traces bei Bedarf vom PO anfordern; obige Zusammenfassung ist Sekundärevidenz.

## 4. Technischer Ansatz des SE und Prüfaufträge

Upstream statisch geprüft: list_knowledge ohne knowledge_id nur Sammlungsmetadaten und direkt zugewiesene Dateien/Notizen; mit knowledge_id paginierte Liste, count=50, hard cap 200. Keine gewöhnliche Einstellung für diese Defaultwerte im geprüften Funktionscode. query_knowledge_files durchsucht Vektorsammlungen und liefert Chunks inklusive file_id; grep_knowledge_files kann ohne vorangehende Dateiliste Textstellen finden. search_knowledge_files ist native Dateinamensuche, query, optional knowledge_id, count=5, skip=0; bei zugeordnetem Bestand laut Code auf diese Sammlungen/Dateien beschränkt, sonst Suche im zugänglichen Bestand. Kein Abruf von Originaltext durch diese Namenssuche. In allen vorgelegten Traces ist search_knowledge_files in injected_names vorhanden, nicht in accepted_names. Core NAMES (Z. 17 ff.) enthält sie nicht.

SE-Präferenz: gezielte Namenssuche bei bekanntem Werk, semantische Suche bei unbekanntem Werk, bei Bedarf grep für Textposition, danach gezielter Originalabruf. list_knowledge als Bestandsübersicht. Keine starre Sequenz erzwingen. Minimaler möglicher Core-Eingriff: Werkzeug in NAMES aufnehmen und in search_provenance/source_status als Suche (nie Originallektüre) berücksichtigen, bestehende Schema-, Aufruf-, Budget- und Schutzprüfungen erhalten. Keine Änderung durchgeführt.

Der QE prüft insbesondere:

1. **Ursachen und Evidenz:** Paginierung vs. unterlassene Recherche, Dokumentauswahl, Modellstochastik und fachliche Synthese auseinanderhalten. Prüfen, ob Erkenntnisse über Dateiposition und frühere Listenparameter belastbar sind. Keine Kausalität aus n=1 oder gleichen Längen ableiten. D-DIR-04 und gezielten PDF-Abruf getrennt würdigen.
2. **Konfiguration ohne Code:** Gibt es in exakt v0.11.4 eine unterstützte Einstellung zur Listenpagination, zur Auswahl nativer Tools oder zur gezielten Wissenssuche, die auch unter SourceGuard greift? Modell-Top-K, RAG-Top-K, Tool-count und Core-Resultatlimits unterscheiden. Thematische Wissenssammlungen, gezielte Zuordnung einzelner Dateien, semantische Suche oder präzisere Nutzung bestehender Paginierung vergleichen. Keine ungeprüfte Übertragbarkeit auf DRS:KI, dort keine Adminrechte.
3. **Reuse-Alternative:** Native search_knowledge_files einschließlich tatsächlicher DB-Suchsemantik (Teilstring, Wildcards, Reihenfolge, Limits, Berechtigungen) prüfen. Eignung für bekannte Werktitel und fragmentierte CIC-Dateien beurteilen. Grenzen: unbekanntes Werk, Trefferpagination, Modellaktivierung, fachliche Auswertung. Kein Ersatz für Originallektüre.
4. **Sicherheit und Integration:** Auswirkungen der Freigabe auf erlaubten Quellenraum, Zugriffskontrolle bei fehlendem Modell-Wissenskontext, Rückgabedaten (insb. Dateinamen/Metadaten), Schema und Argumentprüfung, Datenschutz, Provenienz und Fehlerbehandlung bewerten. Insbesondere keine Erweiterung auf unzulässige Bestände. Prüfen, ob tatsächlich nur die genannten Stellen geändert werden müssten oder weitere Abhängigkeiten/Tests betroffen sind.
5. **Entscheidungsvorlage:** Aufwand, Nutzen, Risiken und DRS:KI-Übertragbarkeit der Alternativen vergleichen. Kleinsten aussagekräftigen Vorabtest empfehlen (ggf. D-DIR-05 mit bestehender Pipe oder native Namenssuche außerhalb der Pipe in isoliertem, berechtigtem DEV-Testmodell mit öffentlichen/synthetischen Daten). Native Namenssuche noch nicht live getestet. Bei Empfehlung für Core-Änderung genaue minimale Änderung und risikoorientierte Regressionen benennen; keine Implementierung. Kein Modellwechsel, keine breite Testkampagne.

## 5. Erwartetes Ergebnis

Kurzes unabhängiges Markdown-Gutachten mit verifizierter Grundlage, Evidenzgrenzen, Alternativenvergleich, priorisierten Findings (ID, Befund, Beleg, Schwere, Auswirkung, kleinste Maßnahme) und eindeutiger Empfehlung: Freeze beibehalten oder eng begrenzte Änderung dem PO zur gesonderten Freigabe vorlegen. Aussagekraft tatsächlich ausgeführter Tests getrennt von statischer Prüfung. Keine erfundenen Quellen, Aufrufe oder Ergebnisse. G-03 Rechte/Datenfluss bleibt offen; vor jedem neuen Test zulässige Datenverarbeitung sicherstellen.

QE hat keine Schreib-, Baseline- oder Freigabehoheit. Gutachten an PO, unveränderte Archivierung durch SE nach Auftrag. AP8.3 bleibt abgeschlossen, AP8.2 nicht formal abgenommen. Keine Produktivfreigabe, kein Merge nach main.
