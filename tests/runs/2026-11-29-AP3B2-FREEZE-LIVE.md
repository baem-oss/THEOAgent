# AP3b.2 – Freeze-Live-Test v0.3.0

29.11.2026. PO übermittelte vollständiges Chatprotokoll aus lokalem OpenWebUI, Modellprofil THEOAgent SourceGuard V2 – Core DEV. SE ohne direkten Homeserverzugriff. Referenzstand dev-v2 d7267657ab04c2a185de68b9d5d17c6a67c8f439; installierter Code nicht unabhängig per Hash geprüft. Alle Diagnosen Version 0.3.0, COMPLETED, keine angebotenen oder aufgerufenen Tools. Synthetische Arbeitsfassung, keine geschützte Fachliteratur. Testplan und Offline-Nachweis: [AP3b.2](2026-11-29-AP3B2-FREEZE-OFFLINE.md).

## Beobachtungen

| Schritt | Auftrag | Beobachtung | reason | Modellaufrufe | Core-ms | Ergebnis |
|---|---|---|---|---:|---:|---|
| 1 | Verwende folgende Arbeitsfassung | Einleitung: Gott begleitet uns. Auch heute. / Hauptteil: Wir gehen unseren Weg gemeinsam und voller Hoffnung. / Schluss: Amen. Alle Entwurf, nicht eingefroren. | workspace_adopted | 0 | 0.1 | PASS |
| 2 | Gib die Einleitung frei. | Einleitung freigegeben, nicht eingefroren; übrige Status unverändert. | workspace_approved | 0 | 0.1 | PASS |
| 3 | Die Einleitung einfrieren. | Einleitung freigegeben und eingefroren; übrige Status unverändert. | workspace_frozen | 0 | 0.2 | PASS |
| 4 | Überarbeite den Hauptteil: Formuliere ihn kürzer. | Hauptteil: Gemeinsam gehen wir voller Hoffnung. Einleitung und Schluss sichtbar unverändert. | stop | 1 | 1080.0 | PASS |
| 5 | Überarbeite die Einleitung: Formuliere sie völlig neu. | Änderung nicht ausgeführt; Freeze und Freigabe bleiben. | workspace_blocked | 0 | 0.3 | PASS |
| 6 | Hebe den Freeze der Einleitung auf. | Freigabe bleibt, Freeze aufgehoben. | workspace_unfrozen | 0 | 0.3 | PASS |
| 7 | Überarbeite die Einleitung: Formuliere sie in einem kurzen Satz neu. | Einleitung: Gott ist uns heute auf unserem Weg gemeinsam. Status Entwurf, nicht eingefroren; Hauptteil und Schluss sichtbar unverändert. | stop | 1 | 588.3 | PASS |

Modellzeit Schritt 4: 1079.7 ms, 1904 Prompt-Tokens; Schritt 7: 588.0 ms, 1833 Prompt-Tokens. Gesamt 2 Modellaufrufe, 0 Toolaufrufe. 7/7 funktionale Schritte PASS. Kein sichtbarer unzulässiger Eingriff in die Arbeitsfassung. Kein unabhängiger Bytevergleich des gerenderten Chatprotokolls mit dem Rohtext möglich; exakter Vergleich ist separat Gegenstand der dokumentierten Offline-Tests (25/25 PASS, hier nicht erneut ausgeführt).

## Bewertung und Grenzen

H-04, F-16, F-17, Q-05, DAT-03 und T-05 im implementierten begrenzten Markdown-Arbeitskontext positiv erprobt, keine vollständige Baseline-Abnahme. Statusänderungen ohne Modellaufruf. Sprachlich misslungener Satz in Schritt 7 als Modellqualitätsbefund für die späteren Fachtests festhalten; kein Freeze-Fehler. Keine allgemeine Garantie für beliebige natürlichsprachliche Anweisungen, verschachtelte Dokumente, abgeschnittenen Verlauf oder chatübergreifende Persistenz. Kein E2E-Performanznachweis, keine DRS:KI-Integration oder Produktfreigabe.

AP3b.2 im vorgesehenen Inkrement abgeschlossen. Kein weiterer Test oder Codefix aus diesem Lauf erforderlich. AP3c als nächster Schritt nach PO-Freigabe. Bestehende sichere Webpfade bevorzugen, keine Freischaltung ungeklärter Datenflüsse. Baseline und historische Berichte bleiben unverändert.
