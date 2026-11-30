# Gutachterauftrag – THEOAgent AP8.2: Quellenarbeit und Entwicklungsstrategie

**Auftraggeber:** PO; **Gutachter:** unabhängiger QE; **Stand:** 30.11.2026.
PO-GO im SE-Dialog nach Empfehlung zur Wiedereinschaltung des QE. Keine Produktivfreigabe.

## 1. Auftrag

Begutachte unabhängig die bisherige AP8.2-Quellenarbeit, insbesondere die CIC-Entwicklungsiteration, im Zusammenhang mit der AP7-Evaluation und dem freigegebenen AP8-Arbeitsprogramm. Liefere eine Entscheidungsvorlage für den PO: Welche Verbesserungen sind tatsächlich nachgewiesen, welche Risiken bleiben, welche nächste Maßnahme ist unter KISS und Reuse before Build gerechtfertigt? Prüfe ausdrücklich auch die Option, weitere technische Optimierungen einzustellen. Kein Auftrag zur Implementierung.

## 2. Verbindliche Grundlage

GitHub ist technische SSOT: https://github.com/baem-oss/THEOAgent
Entwicklungsbranch: `dev-v2-core-0.4.5`.
Referenzstand der Begutachtung: `3c5fa422ee135f09863df4f0721308e1d01b0777` (Live-Bilanz); getesteter Kandidat `d91c7b5669301e3ea3cd91882499d2319e43fd5d`. Der Referenzstand ist ein reproduzierbarer Prüfbezug, keine alternative SSOT. Aktuellen Branch und etwaige Abweichungen eigenständig prüfen; keine eigenmächtige Festlegung eines neuen verbindlichen Stands.

- [Baseline v2.1.0](../requirements/BASELINE.md), [Abnahmeprofil](../requirements/ACCEPTANCE_PROFILE.md), [PO-Freigabe](../requirements/PO_APPROVAL_V2.1.0.md).
- [AP7-Gutachten](2026-11-30-AP7-QE-GUTACHTEN.md), [PO-freigegebene Disposition](2026-11-30-AP7-QE-DISPOSITION.md).
- [AP8.2 Live-Bilanz](../testing/AP8_2_CIC_INDEX_LIVEBILANZ_2026-11-30.md) (zentrale neue Evidenz).
- [Quellenarbeit](../testing/AP8_2_QUELLENARBEIT_2026-11-30.md), [Recherchestrategie](../testing/AP8_2_CIC_RECHERCHESTRATEGIE_2026-11-30.md), [Timeout](../testing/AP8_2_CIC_TIMEOUT_2026-11-30.md), [Strukturprototyp](../testing/AP8_2_CIC_STRUKTURPROTOTYP_2026-11-30.md).
- [Testkorpus](../testing/AP7_FACHLICHER_TESTKORPUS_v1.0.md), [R01-Nachtests](../../tests/runs/AP8_2/), [Modellvergleich](../../tests/runs/2026-11-29-AP4-MODELLVERGLEICH.md).
- [Systemprompt v0.5.2](../../config/local-dev/SYSTEMPROMPT_v0.5.2.md), [Quellenprüfung](../../config/local-dev/skills/theologische-quellenpruefung/SKILL.md), [Index-Skill](../../config/local-dev/skills/cic-rechercheindex/SKILL.md), [CIC-Generator](../../tools/local_dev/cic_split_prototype.py).

Weitere Artefakte bei Bedarf aus dem Repository lesen. Fehlende Rohantworten, Traces, Toolparameter, Originaltexte oder Konfigurationsexporte als Evidenzgrenzen ausweisen; falls entscheidend, beim PO anfordern. Keine Behauptung ausgeführter Tests oder Quellenlektüren ohne tatsächlichen Nachweis.

## 3. Prüffragen

1. **Evidenz und Methodik:** Stichproben der SE-Aussagen gegen verfügbare Primärevidenz prüfen. Messwerte und Summen nachrechnen. Reguläre Dialogläufe, gezielte technische Diagnosen, historische Ergebnisse und statische Prüfungen trennen. Kleine Fallzahl, Konfigurationswechsel, fehlende Rohpayloads und mögliche alternative Ursachen berücksichtigen. Keine statistische Abnahme aus selektiven Nachtests ableiten.
2. **Fachliche Qualität:** R02 und R03 gegen bestehendes Orakel beurteilen. R03/A2 insbesondere auf praktische Gebrauchstauglichkeit, fehlende erneute Strafnormlektüre, präzise Zuordnung der Strafnorm und frühere schwere Fehler prüfen. PASS* ist keine formale Q-02-Abnahme. H-01/Q-04 und Nichtkompensation früherer schwerer Fehler beachten. R01-Nachtests im Gesamtbild berücksichtigen. Keine nicht nachgewiesenen Originalprüfungen anrechnen.
3. **Fehlerursachen:** Rechercheaktivierung, Quellenerschließung, Werkzeugausführung und fachliche Verarbeitung getrennt analysieren. CIC-F01–F07 aus Live-Bilanz prüfen. Paginierung, Timeout-Signaturen, 38-Zeichen-Fehler, abweichende Textlängen und Modellkontext nicht als bewiesene Ursachen behandeln, soweit nur Indizien vorliegen.
4. **Architektur:** Nutzen, Kosten, Wartbarkeit und Risiken der CIC-Aufteilung, MD-Index-/Skill-Variante und bisherigen Prompt-/Skill-Änderungen bewerten. Prüfen, ob ein spezifischer Risikobereich Kirchenrecht vorliegt oder ein allgemeines Problem. SourceGuard Core v0.4.6 bleibt eingefroren; keine neue Function, Agentenarchitektur oder Core-Änderung ohne konkreten Bedarf und gesonderte PO-Entscheidung.
5. **Weiteres Vorgehen:** Priorisiere eine kleine Zahl wirksamer Maßnahmen einschließlich Nichtstun, Rückfall oder Beibehaltung der Prototypen. Beurteile einen schlanken kontrollierten Vergleich mit nicht kirchenrechtlicher theologischer Fachliteratur (bestehende Korpusfälle nutzen). Beobachtung des PO zum Domänenunterschied ist Hypothese, kein reproduzierter Nachweis. Keine neue Modellwechselstrategie; Gemma ist gesetzt. AP8.3 Fachanwender-Handreichung berücksichtigen; AP8.4 bleibt optional und gesondert freigabepflichtig. G-03 Rechte/Datenfluss vor neuen Läufen mit geschützten Werken klären. Lokale DEV-Ergebnisse nicht auf DRS:KI übertragen.

## 4. Rahmen und Entscheidungen

THEOAgent ist dialogischer Assistent für qualifizierte Fachanwender. Maßgeblich ist das freigegebene Abnahmeprofil v2.1.0: mindestens 90 % PASS@3 fachlicher Antwortschritte, fachliche Nachsteuerung einschließlich konkreter Quellenvorgaben zulässig, rein technische Retries getrennt; keine Kompensation harter Verstöße oder schwerer Fehler. Erstantwortqualität separat ausweisen. Keine Baseline-Revision im Review. Geschlossene A7-02/A7-03 nicht als neue Entwicklungsaufträge öffnen; verbleibende Risiken dürfen benannt werden. PO entscheidet über Anforderungen, Priorität, Rechte und Freigabe. SE verantwortet technische Umsetzung. QE hat keine Repository-Schreib-, Baseline- oder Freigabehoheit.

## 5. Erwartetes Gutachten

Management Summary; tatsächlich verifizierte Grundlage und Evidenzgrenzen; unabhängige Gegenprüfung der Testergebnisse; fachliche und technische Bewertung; Architektur-/Wartbarkeitsbewertung; priorisierte Findings; konkrete Entscheidungsvorlage und abschließendes Urteil.

Je Finding: eindeutige ID, Befund, überprüfbare Evidenz (Pfad und Commit, ggf. Textstelle), Auswirkung, Schweregrad (kritisch/hoch/mittel/gering), kleinste geeignete Maßnahme und Notwendigkeit (zwingend/empfohlen/optional). Beobachtung, Hypothese und Empfehlung klar trennen. Bei unzureichender Evidenz ausdrücklich „nicht nachgewiesen“ statt PASS oder FAIL für eine nicht durchgeführte Prüfung.

Gutachten dem PO als Markdown vorlegen. Keine eigenständige Ablage oder Änderung am Repository durch QE. SE archiviert erhaltenes Gutachten unverändert nach PO-Auftrag, erstellt getrennte Findings-Disposition; PO entscheidet. Keine weiteren Implementierungsänderungen vor dem Review empfohlen. AP8.2 insgesamt nicht als abgeschlossen oder abgenommen deklarieren, offene L03-/weitere Nachtests und AP8.3 separat betrachten.
