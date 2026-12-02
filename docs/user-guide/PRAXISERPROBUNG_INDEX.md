# THEOAgent – Praxiserprobung in DRS:KI

Stand: 02.12.2026. Branch: `Praxiserprobung`. Ausgangscommit: `f70ce01153aaf1cd782f7f8617014384b7f9fa8d`.

Dieser Branch bündelt die Vorbereitung und Organisation der offenen fachlichen Praxiserprobung (AP11). Er basiert auf dem Entwicklungsstand, ohne diesen zu verändern. Die hier aufgeführten Dateien verbleiben an ihren bisherigen Pfaden; keine redundanten Kopien.

## 1. Unterlagen für die Fachanwender

| Dokument | Status |
|---|---|
| [Fachanwender-Handreichung v1.0.2](THEOAgent_Fachanwender_Handreichung_v1.0.2.md) | PO-freigegeben am 02.12.2026; Einsatzvorbehalte beachten |
| [Leitfaden für die Praxiserprobung v1.0.0](THEOAgent_Leitfaden_Praxiserprobung_v1.0.0.md) | Entwurf; QE-Review und PO-Abnahme offen |
| Rückmeldevorlage und ausgefülltes Beispiel | Im Leitfaden, Abschnitt 5; keine separate Kopie |

Die Erprobung ist explorativ: keine vorgegebenen Aufgaben oder Mindestzahlen. Die Fachanwender wählen ihre Aufgaben selbst. Auffällige positive und negative Erfahrungen dokumentieren; ursprüngliche Frage separat und Antwort einschließlich Diagnose über Kopiersymbol sichern, soweit Weitergabe zulässig.

## 2. Interne Unterlagen für PO, SE und QE

- [QE-Prüfauftrag Praxiserprobung](../reviews/2026-12-02-QE-PRUEFAUFTRAG_PRAXISERPROBUNG_v1.0.0.md) – Review offen; prüft den ausdrücklich referenzierten Entwurfscommit.
- [QE-Prüfbericht Fachanwender-Handreichung](../reviews/2026-12-02-QE-PRUEFBERICHT_FACHANWENDER_HANDREICHUNG_v1.0.2.txt).
- [SE-Disposition Fachanwender-Handreichung](../reviews/2026-12-02-SE-DISPOSITION_FACHANWENDER_HANDREICHUNG_v1.0.2.md) – einschließlich offener AP10-Prüffälle und Nebenbefunde.
- [Arbeitsprogramm AP9–AP12](../drs-ki/AP9_AP12_ARBEITSPROGRAMM_2026-12-01.md) – verbindliche Projektabgrenzung; historische Referenz auf Handreichung v1.0.1 durch PO-Abnahme v1.0.2 überholt, übrige Vorgaben unverändert.
- [Requirements-Baseline v2.1.0](../requirements/BASELINE.md) – unverändert.
- [Core-Freeze](../architecture/PO_CORE_FREEZE_0.4.6_2026-11-30.md).
- [SourceGuard Core v0.4.6](../../tools/local_dev/sourceguard_v2_core.py) – unverändert, kein Nachweis produktiver oder gleichwertiger DRS:KI-Integration.
- [Historischer DRS:KI-Teststand](../drs-ki/TESTSTAND_KNOWLEDGE_WEBSUCHE_SOURCEGUARD_2026-11-18.md) – nicht mit aktuellem Zielsystemstand gleichsetzen.

## 3. Offene Voraussetzungen vor Beginn

- AP9-Machbarkeit und AP10-Integration/Zielsystemtests abschließen bzw. zulässigen Einsatzumfang explizit festlegen.
- Freigaben durch PO und Betreiber für AP11; G-03 und Zulässigkeit der konkreten Datenverarbeitung und Weitergabe klären.
- Sichtbarkeit und Aktivierung der Diagnoseausgabe, Kopierfunktion, Schutz der Diagnosedaten sowie Zuordnung zur tatsächlich eingesetzten Version prüfen.
- Dokumentenverarbeitung im Zielsystem prüfen; Einsatzvorbehalte der Handreichung berücksichtigen.
- Erprobungsleitfaden nach QE-Review durch PO abnehmen.
- Zugang, Ansprechpartner, Zeitraum und Rückmeldekanal festlegen. E-Mail, vorhandenes Ticketsystem oder digitales Rückmeldeformular sind Optionen, keine Entscheidung. Bestehende geeignete Lösung bevorzugen.
- Keine ungeklärten personenbezogenen oder geschützten Inhalte in der Erprobung oder im Repository ablegen.

## 4. Branch-Abgrenzung

`Praxiserprobung` dient der Organisation und den Unterlagen zur fachlichen Erprobung. Die Entwicklungs- und Requirements-Hoheit verbleibt beim bestehenden Entwicklungsbranch. Tatsächliche technische DRS:KI-Zielsystembefunde werden entsprechend dem Arbeitsprogramm weiterhin auf `drs-ki-test` dokumentiert. Hier können freigegebene Verweise und zulässige, anonymisierte Auswertungen der Praxiserprobung gebündelt werden. Rohdialoge und Diagnosen nicht ungeprüft ins Repository übernehmen. Kein Merge nach main ohne PO-Freigabe.

Die Anlage dieses Branches ist keine Installations-, Rechte-, Release- oder Einsatzfreigabe. Die Unterlagen für Fachanwender sind von internen Entwicklungs- und Reviewunterlagen zu unterscheiden.
