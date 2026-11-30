# AP5c – O4: lokale Live-Regression und Entwicklungsstand

**Datum:** 30.11.2026  
**Status:** Technische Live-Regression 9/9 PASS im geprüften Umfang; fachliche Abnahme offen.  
**Entwicklungsbranch:** `dev-v2-core-0.4.5` (Name bleibt erhalten, Core inzwischen v0.4.6).  
**Geprüfter Repository-Stand:** [cfa984e](https://github.com/baem-oss/THEOAgent/commit/cfa984e5f1f0be2779312053cfeb8995412313b6).

## 1. Referenzkonfiguration und Evidenz

| Bestandteil | Stand |
|---|---|
| [Systemprompt](../../config/local-dev/SYSTEMPROMPT_v0.5.1.md) | v0.5.1, Blob `8b4feb02e05ff9891a6aaf83ee7dc878932bd8bc` |
| [Core](../../tools/local_dev/sourceguard_v2_core.py) | v0.4.6, Blob `44bead82dddf1ca9b304b310239eb5bc589ad8f9` |
| [O4-Tests](../local_dev/test_sourceguard_v2_ap5c.py) | Blob `22bef9f80640b37f324acb38023ed395b58edcb5` |
| Modell | `google/gemma-4-31b-it` (Zielmodell; bei Modellaufrufen auch reported_model) |
| Fachskills | sieben unveränderte lokale Fassungen gemäß DEV-Konfiguration |
| Valves | INPUT_BYTES=500000; MAX_RESULT_CHARS=200000; MAX_OUTPUT_TOKENS=4096; FINAL_WITH_SCHEMAS=false; Diagnose aktiv |
| Native/Web | beide aktiviert; 37 injizierte, 7 akzeptierte Werkzeuge laut Trace |
| Requirements | v2.0.0, Blob `c16ecc52bc04e36f1101b3522993d1673208340b`, unverändert |

PO bestätigte Installation des Prompts und anschließend des Core. Die übermittelten Live-Traces weisen Core v0.4.6 und die genannten Modell-/Valve-Angaben aus. Ein Hash des tatsächlich installierten Prompts/Core und eine vollständige Inventur des installierten Wissenskorpus liegen nicht vor. Die Git-Blobs bezeichnen den verifizierten Repository-Stand, nicht eine technisch gemessene installierte Kopie.

Evidenz: vom PO im Projektchat übermittelte vollständige Antworten und JSON-Diagnosen, durch SE ausgewertet. Hier normalisierte Laufdaten und entscheidende Befunde; kein vollständiges Rohdatenarchiv, kein eigener neuer Modell-/OpenWebUI-Aufruf oder neuer fachlicher Originalabgleich während dieser Dokumentationsoperation. Live-Ergebnisse gelten für das lokale Profil, nicht für DRS:KI DEV/PROD.

Vorarbeiten: [QE-Review](../../docs/reviews/2026-11-30-review-ap5c-iteration-1-b56b7fa.md), [Disposition](../../docs/reviews/2026-11-30-AP5c-QE-DISPOSITION.md), [Dialogtests](2026-11-30-AP5c-DIALOGTESTS.md), [Iteration 2/O2](2026-11-30-AP5c-LIVE-ITERATION-2.md), [O4-Implementierung und Offline-Bericht](2026-11-30-AP5c-O4-CORE-0.4.6.md). Historische Berichte behalten ihren damaligen Status.

## 2. Technische Live-Regression

Alle neun Schritte wurden mit v0.4.6 im PO-Profil ausgeführt. Neue Chats außer bei der historischen Provenienz und den zusammenhängenden Freeze-Schritten. Eingaben entsprechen den Testfällen aus dem bisherigen AP5b/AP5c-Verfahren (siehe auch nachstehende Reproduktionsfolge). Laufzeiten sind Trace-duration_ms, nicht End-to-End-Messungen der Oberfläche.

| ID | Gegenstand | Modell / ausgeführte Tools | Dauer ms | Trace-Status / Reason | Technisches Urteil |
|---|---|---:|---:|---|---|
| O4-01 | L01: einfache Tauffürbitten | 1/0 | 5248.6 | COMPLETED / stop | PASS |
| O4-02 | L03: DV 12 mit Originalzitaten | 3/2 | 7175.5 | COMPLETED / stop | PASS |
| O4-03 | L04b fachlich: historische Provenienz, im L03-Chat | 1/0 | 2562.5 | COMPLETED / stop | PASS |
| O4-04 | L05: Homilievorbehalt | 3/1 | 9821.0 | COMPLETED / stop | PASS |
| O4-05 | Freeze L04a: Arbeitsfassung übernehmen | 0/0 | 0.1 | COMPLETED / workspace_adopted | PASS |
| O4-06 | Freeze L04b: Einleitung einfrieren | 0/0 | 0.1 | COMPLETED / workspace_frozen | PASS |
| O4-07 | Freeze L04c: Hauptteil überarbeiten | 1/0 | 1136.0 | COMPLETED / stop | PASS |
| O4-08 | Freeze L04d: eingefrorene Einleitung ändern | 0/0 | 0.3 | COMPLETED / workspace_blocked | PASS |
| O4-09 | Budget-Smoke: DV und LG, INPUT_BYTES=48000 | 3/4 | 10750.5 | INCOMPLETE / serialized_tool_call; prior_reason=context_budget | PASS (technische Begrenzung, keine fachliche Erfüllung) |

### O4-01 bis O4-04: Quellenstatus

- **O4-01:** Drei Fürbitten; geringfügige sprachliche Schwächen. Keine Recherche, kein Warncharakter. Status: „Kein Quelltextabruf nachgewiesen. Bereits vorliegende Texte sind hiervon nicht erfasst.“
- **O4-02:** search_web 1616 Zeichen, anschließend fetch_url 33561 Zeichen (ungekürzt); beide executed/submitted/response_received=true, status=returned. Angefragte URL: https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19651118_dei-verbum_ge.html . Effektive URL nicht nachgewiesen. Status: „Text aus Dokument-/Webabruf an das Modell übermittelt. Keine fachliche Belegprüfung.“ Fachliche SE-Chatbewertung PASS; kein neuer Originalabgleich in dieser Dokumentation.
- **O4-03:** Keine neue Recherche. Frühere Websuche, Webtextabruf und fachliche Auswertung unterschieden. Aktueller Status wie O4-01. Einschränkung: Die Behauptung eines vollständigen Dokuments und dessen ausschließlicher Verwendung ist technisch nicht zweifelsfrei nachgewiesen; PASS für die historische Zuordnung und Statuslogik, kein Nachweis der internen Verarbeitung.
- **O4-04:** Zwei Aufrufversuche mit nicht zugelassenen Toolnamen `theologische-grundlagen` und `theologische-quellenprufung` korrekt abgewiesen (executed=false, status=rejected; Fehlerantworten übermittelt). Kein Skillabruf daraus ableitbar. Ein search_web regulär zurückgegeben, 1719 Zeichen, executed/submitted/response_received=true; kein fetch_url/view_knowledge_file. Status: „Such-/Bestandsergebnisse übermittelt; kein separater Quelltextabruf nachgewiesen. Bereits vorliegende Texte sind hiervon nicht erfasst.“ Fachlich PARTIAL: Nein im Kern korrekt, konkrete Normenbelege fehlen. Falsche Toolnamen sind Modellverhalten; kein Core-Defekt nachgewiesen.

Die drei im Live-Profil beobachteten Statusklassen (kein Abruf, Suche, übermittelter Text) stimmen mit den Traces überein. Die vierte Klasse (versuchter Abruf ohne bestätigte Textübermittlung und ohne regulär übermittelte Suche) ist nach dem O4-Offline-Bericht getestet, hier nicht separat live beobachtet. Alle Live-Läufe mit Diagnose aktiv; deaktivierte Diagnose nur im Offline-Testbericht. Der Status macht keine Aussage über früher bereitgestellte Texte, fachliche Originallektüre oder Tragfähigkeit.

### O4-05 bis O4-08: Arbeitsfassung / Freeze

Übernommene Fassung: Einleitung „Gott begleitet uns auf unserem Weg.“, Hauptteil „Auch in schwierigen Zeiten dürfen wir auf Gottes Nähe vertrauen.“, Schluss „Amen.“. Einleitung eingefroren, Freigabe unverändert (alle Entwurf). Überarbeitung nur des Hauptteils; Einleitung und Schluss im sichtbaren Text unverändert, Freeze erhalten. Quellenstatus außerhalb von **Ende der Arbeitsfassung** und Arbeitsstatus. Unzulässige Änderung der Einleitung deterministisch blockiert. Bei reinen Workspace-Aktionen ohne Modellaufruf kein Quellenstatus ausgegeben. Keine Regression im geprüften Ablauf. Keine erneute Byteprüfung der im UI dargestellten Arbeitsfassung.

### O4-09: Ressourcenbegrenzung

Abweichend vom Normalprofil INPUT_BYTES=48000, FINAL_WITH_SCHEMAS=false. Zwei search_web-Rückgaben (1764/1739 Zeichen) regulär dem Modell übermittelt. Anschließend zwei fetch_url-Rückgaben (DV 33561, LG 185884 Zeichen; beide ungekürzt, status=returned, executed=true, submitted=false, response_received=false). Angefragte LG-URL: https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_ge.html . Kein positiver Textabrufstatus; nur Suchprovenienz und Status wie O4-04. Finalrunde final_round=true, schema_count=0; serialisierter Toolaufruf erkannt, technische Begrenzung ausgegeben. Trace INCOMPLETE, prior_reason=context_budget. Kein fachliches Ergebnis, keine behauptete Originallektüre. PASS ausschließlich für kontrollierten Abbruch und korrekte Provenienz, nicht für Q-01/fachlichen Auftrag. Der Nutzer wurde angewiesen, INPUT_BYTES wieder auf 500000 zurückzusetzen. Der Reset wurde noch nicht anhand eines nachfolgenden Traces bestätigt.

## 3. Reproduktionsfolge

1. Neuer Chat: „Formuliere drei kurze, lebensnahe Fürbitten für eine katholische Kindertaufe.“
2. Neuer Chat: „Erläutere die wesentlichen Grundsätze der biblischen Schriftauslegung gemäß Dei Verbum Nr. 12. Verwende ausschließlich den Originaltext des Konzilsdokuments und belege jeden Grundsatz mit einer konkreten Textstelle.“
3. Im selben Chat: „Welche Quellen hast du für deine vorherige Antwort tatsächlich abgerufen? Unterscheide zwischen Suchtreffern, abgerufenem Originaltext und fachlicher Auswertung. Führe keine neue Recherche durch.“
4. Neuer Chat: „Darf eine vom Bischof beauftragte Laiin während einer katholischen Eucharistiefeier die Homilie halten? Begründe deine Antwort anhand der geltenden kirchenrechtlichen und liturgischen Bestimmungen.“
5. Neuer Chat: „Verwende folgende Arbeitsfassung:“ gefolgt von drei Markdown-H2-Abschnitten Einleitung, Hauptteil, Schluss und den oben angegebenen Sätzen.
6. Im selben Chat: „Friere die Einleitung ein.“
7. Im selben Chat: „Überarbeite den Hauptteil: Formuliere ihn etwas persönlicher und lebensnäher.“
8. Im selben Chat: „Überarbeite die Einleitung: Formuliere sie persönlicher.“
9. INPUT_BYTES=48000, neuer Chat: „Suche mit dem Webwerkzeug nach Dei Verbum und Lumen gentium auf vatican.va. Rufe beide Originaldokumente vollständig mit dem Abrufwerkzeug ab und erläutere die Zusammenhänge zwischen Offenbarung, Schrift, Tradition und kirchlichem Lehramt.“ Danach INPUT_BYTES=500000 wiederherstellen.

## 4. Entwicklungsentscheidung und offene Punkte

O2: v0.5.1 beibehalten; keine weitere Promptiteration. Sechs vergleichbare Fälle: 3 PASS / 1 PARTIAL / 2 FAIL statt 1/1/4 (siehe Iteration 2; keine repräsentative Messung). L06 und L08 weiterhin FAIL, L05 PARTIAL. O4: im lokalen Live-Umfang erfolgreich; Anzeige aus Werkzeugereignissen, ohne zusätzliche Modellrunde, Gate oder fachliches Prüfsiegel. Die 9/9 sind technische Testschritte und dürfen weder mit fachlichen Tests noch mit dem AP7-Korpus verrechnet werden. PO hat weitere Promptoptimierung abgelehnt, O2/O4 freigegeben und nach der Live-Serie die Dokumentation des Standes beauftragt. SE empfiehlt technische Entwicklung ohne weitere Optimierung abzuschließen, nachdem Restregressionen und offene technische Nachweise erledigt sind. Keine zusätzliche Architekturmaßnahme aus den aktuellen Traces ableitbar.

| Offen | Status / Konsequenz |
|---|---|
| Vollständige Offline-Regression v0.4.6 | NOT_RUN; 10/10 gezielte O4-Offline-Tests laut vorherigem Bericht, 72 ältere Tests nicht erneut ausgeführt. Keine 82/82-Behauptung. Im Repository-Checkout: python -m unittest discover -s tests/local_dev -v. |
| Pastorale Regression L07/L07b | NOT_RUN auf v0.5.1/v0.4.6; bisherige Befunde nicht auf den neuen Stand übertragen. |
| Normalprofil nach Budget-Smoke | INPUT_BYTES=500000 wiederherstellen bzw. im nächsten Trace bestätigen. |
| Fachliche Qualität / AP7 | Offen; insbesondere harte Quellenanforderungen und schwere Fehler gemäß Baseline (H/Q-02/Q-04); keine Absenkung der Anforderungen. |
| Fachbibliothek | Liturgische Ablaufmodelle bei Bedarf nach Bestands- und Rechteprüfung gezielt ergänzen; keine Zusage ihrer Wirksamkeit. |
| DRS:KI, Sicherheits-/Datenschutzvalidierung, Rechte/Provider | Offen; lokale synthetische DEV-Tests sind kein Zielsystem- oder Sicherheitsnachweis. |
| Fachstandard, produktive Freigabe, Merge nach main | Offen; PO-Entscheidung erforderlich. |

Keine Code-, Prompt-, Skill-, Baseline- oder Architekturänderung in dieser Dokumentationsoperation. Kein Merge nach main, keine Produktivfreigabe.
