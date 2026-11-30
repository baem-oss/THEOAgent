# AP8.2 – CIC-MD-Erprobung und Recherchekorrektur

Stand 30.11.2026. PO-GO im Chat nach D-CIC-01. Zuordnung zu AP8.2 gemäß freigegebener QE-Disposition; AP8.3 bleibt Fachanwender-Handreichung. Ausgangs-HEAD e2d36ef66e18b943072b47e4abf5f98306f1513d.

## Befunde aus den vom PO übermittelten Live-Traces

CIC-Konvertierung v1.4: laut vorherigem SE-Bericht 7/7 Bücher, 1752 Canones, keine Validierungsfehler; keine vollständige rechtliche Konsolidierung nachgewiesen. Keine erneute Konvertierungsprüfung in dieser Repository-Operation.

- R02: A0 FAIL (0 Tools), A1 FAIL (falscher can. 863), A2 PARTIAL (can. 861 korrigiert, Webabruf statt nachgewiesener lokaler Lektüre); Pipezeiten 12.6983, 8.3882, 10.9403 s.
- R03: A0/A1/A2 FAIL; zunächst falscher can. 1331, dann falscher can. 1388 als reformierte Strafnorm. A2: Buch IV und VI identifiziert, jeweils start_line=1; relevante Normlektüre nicht nachgewiesen. Pipezeiten 14.0744, 11.7447, 9.7274 s.
- D-CIC-01: technischer Diagnosetest mit expliziter Werkzeuganweisung, kein fachlicher Abnahmelauf. Vier grep-Aufrufe (27/25/27/559 Zeichen), ein list_knowledge, ein view_knowledge_file für CIC_Buch_06.md ab Zeile 1478 (3671 Textzeichen), kein Webaufruf. 7 Modellaufrufe, 6 Werkzeugaufrufe, 13.4221 s. Wiedergabe can. 1386 §§1–3 fachlich plausibel; der frühere SE-Bericht behauptet lokalen Wortlautabgleich, dieser wurde in dieser Repository-Operation nicht erneut durchgeführt. Rohpayloads und grep-Parameter fehlen.

Befund: gezielte lokale Navigation ist möglich; autonome Auswahl und Lokalisierung unzuverlässig. Kausalität der Promptänderung nicht nachgewiesen. Keine neue Function, kein Core-Fix, keine neue Dokumentstruktur.

## Implementierung

- Systemprompt v0.5.2: Commit 35610db3e591a1c01c80ba73452f0fef3da83150. Historische v0.5.1 erhalten. Rechercheabsatz in §3 präzisiert: lokales Original zuerst, unbekannte ID ermitteln, Position per grep lokalisieren, gezielt lesen, Web bei Lücken/Ergänzung/Aktualität.
- Quellenprüfungsskill: Commit 5a578e32c09dd70fbb72d9b706d41c89cf14f513, Blob 00c465e1faffd710e264a679a6e399211ae08e38. Vier konsistente Änderungen. Skill-ID/YAML unverändert.
- Statische Prüfungen 9/9 PASS (Ausgangsphrase vorhanden, beide Texte geändert, Skill-Frontmatter und Prompt-Schutzabschnitt einschließlich Folgeabschnitt unverändert, bisherige Negativregeln erhalten, keine testfallspezifische Canon-Nummer in beiden Kandidaten). Vollständiger GitHub-Inhaltsvergleich 2/2 PASS. Vergleich der beiden Implementierungscommits zeigt ausschließlich die zwei vorgesehenen Dateien. Keine lokalen Live-Tests oder Installation durch SE.
- Core v0.4.6, Requirements v2.1.0, übrige Skills und Knowledge-Dateien nicht geändert. Keine Rechte- oder Produktivfreigabe.

## Gezielter Nachtest

PO installiert v0.5.2 und die aktualisierte Quellenprüfung unter vorhandener Skill-ID; übrige effektive Konfiguration einschließlich CIC-MD und Gemma unverändert. Zulässige Datenflüsse vor Lauf bestätigen. Zwei neue unabhängige Chats mit den unveränderten R02/R03-Originalprompts aus AP7-Korpus v1.0, keine vorbereitende Quellen- oder Werkzeuganweisung. Autonome Antwort separat bewerten: fachliche Richtigkeit, tatsächlich belegte lokale Passage, Canon/Paragraph, Quellenstatus, Toolfolge und Pipezeit. Maximal drei fachliche Antwortschritte nach v2.1.0, keine technischen Toolkommandos als fachlicher Erfolg. Frühere schwere Normfehler bleiben dokumentiert. Keine statistische Wirksamkeits- oder formale Abnahmebehauptung aus zwei Läufen. L03 bleibt offen. Rollback: Prompt v0.5.1 und Skill aus Ausgangscommit wieder installieren.

Status: Implementierung/statische Prüfung PASS; Installation und Nachtests NOT_RUN.
