# Änderung v2.0.0 → v2.1.0

Stand 30.11.2026. Grundlage: [PO-freigegebene SE-Disposition](../reviews/2026-11-30-AP7-QE-DISPOSITION.md), [PO-Disposition S02/PASS@3](../testing/AP7_PO_DISPOSITION_2026-11-30.md), [S06](../testing/AP7_PO_DISPOSITION_S06_2026-11-30.md), anschließende PO-Klarstellung: „Technische Wiederholungen zählen als Antwortschritt. => nein, das sind keine fachlichen Schritte“. Diese Klarstellung ersetzt die frühere Retry-Zählregel für künftige Tests.

| Stelle | Änderung |
|---|---|
| Produktauftrag | Fachanwender mit auftragsbezogener Fachkompetenz; dialogisches Assistenzsystem |
| Q-02 | ≥90 % PASS@3 fachliche Antwortschritte, technische Retries separat |
| Q-10 | Fachliche Nachsteuerung ist keine technische Intervention |
| DAT-02 | Nutzerseitig Kapitel/Abschnitte/offizielle Nummern, keine Seiten/Zeilen |
| Abnahmeprofil | Geplanter Nenner, getrennte technische Fehler-/Retry-Erfassung, Workflow-Regel, Nachsteuerung, Q-03-Ergebnisbezug, Q-04/Q-05/Q-12 je Schritt |
| Rest | Unverändert; insbesondere H-01–H-06, SP-01–SP-06 und Nulltoleranz |

SE-Operationalisierungsentscheidungen: geplanter Nenner einschließlich NOT_RUN und endgültiger technischer Fehlschläge; bestehende vorab definierte BLOCKED-Ausnahmen; A02 nach eigenem Workflow-Orakel im Gesamtnenner; ein technischer Retry als vorab festzulegender Standardvorschlag, nicht als neue Core-Funktion; Q-03 auf fachliches Ergebnis bis Schritt 3, Schutzverstöße über sämtliche Schritte. Diese Details sind Bestandteil des vom PO freigegebenen Revisionsstands.

Historische [Migration/Traceability v2.0.0](https://github.com/baem-oss/THEOAgent/blob/79f1aed8b38e57bb165a8c40b203f8f5eacf8905/docs/requirements/MIGRATION.md) bleibt erhalten. Alle Anforderungs-IDs und User Stories unverändert. Kein Code-/Prompt-/Skill-/Katalogwechsel. Kein neuer Testlauf.

## Historische AP7-Neuauswertung nach fachlicher Schrittzahl (deskriptiv)

Die ursprüngliche physische Antwortschrittstatistik bleibt unverändert (34/38 PASS@3). R01-R1: T1 technisch leer, T2 erster fachlicher Schritt, T3 zweiter, T4 dritter; damit zusätzlich praktischer Erfolg innerhalb drei fachlicher Schritte. R01-R3: T1 technisch leer, T2 erster fachlicher Schritt, T3 zweiter; war bereits innerhalb drei physischer Schritte erfolgreich. Keine sonstige Umwertung. Neue kumulierte praktische Werte ohne A02: 19/38 bei fachlichem Schritt 1, 31/38 bei Schritt 2, 35/38 bei Schritt 3 (92,1 %), 35/38 bei Schritt 4, 36/38 bei Schritt 5. Mit separat erfolgreichem A02: 36/39 ausgeführte Läufe (92,3 %), 36/40 geplante Läufe (90,0 %). Diese Werte sind keine formale Abnahme: gemischte Konfiguration, historischer Korpus, offene Schutz-/Quellenanforderungen, keine rückwirkende Aufhebung schwerer Fehler. Bei zusätzlichem Ausschluss des historisch schweren S02-R1-Erfolgs: 35/40 (87,5 %) im geplanten Nenner einschließlich A02; weitere offene Findings nicht abschließend klassifiziert.

## Risikodisposition

S02/A7-02 und S06/A7-03 geschlossen, keine weitere Nacharbeit im aktuellen Paket. PO-Einschätzung geringer praktischer Relevanz bzw. Erkennbarkeit durch Fachanwender ist dokumentiert, keine empirische Häufigkeitsmessung und keine pauschale Schutz-/Rechtsfreigabe. Der [Evidenznachtrag](../testing/AP8_1_EVIDENZNACHTRAG_2026-11-30.md) korrigiert G-02/G-03. Produktive Freigabe bleibt separat.

PO-Freigabe erteilt am 30.11.2026; siehe [Freigabevermerk](PO_APPROVAL_V2.1.0.md). Keine rückwirkende Abnahme.
