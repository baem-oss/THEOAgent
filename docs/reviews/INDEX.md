# Reviews – Verzeichnis

**Zweck:** Ablage unabhängiger Prüfberichte als reproduzierbare **Review-Evidenz**. **Verbindliche Single Source of Truth ist das GitHub-Repository**, nicht der Reviewerbericht oder eine externe QE-Notiz. Die Projektregeln stehen in [WORKFLOW.md](../WORKFLOW.md).

**Ablageort:** `docs/reviews/` im jeweils zugehörigen Repository.
**Benennung:** `YYYY-MM-DD-review-<gegenstand>-<version>-<sha7>.md` (der Suffix bezeichnet den **tatsächlich geprüften Commit**, keine vom QE vorgegebene SHA).
**Ablegeweg:** Der Product Owner entscheidet über die Aufnahme und fachliche Freigabe; der Software Engineer committet. Der Reviewer hat keine Schreib-, Merge-, Hash- oder Freigabehoheit.

## Berichte

| Datum | Gegenstand | Geprüfter Stand | Gesamturteil | BLOCKER / MAJOR / MINOR | Status |
|---|---|---|---|---|---|
| 2026-11-10 | Requirements-Baseline v1.1.0 (THEOAgent) | `b3d901c` | Nicht freigabefähig als Architektur- und Abnahmegrundlage; freigabefähig als fachlicher Anforderungsumfang | 3 / 9 / 6 | Durch [Nachreview zu v1.2.0](2026-11-10-nachreview-requirements-v1.2.0-ab1b0aa.md) fortgeschrieben |
| 2026-11-10 | [Requirements-Nachreview v1.2.0](2026-11-10-nachreview-requirements-v1.2.0-ab1b0aa.md) | `ab1b0aa` | Freigabefähig als Requirements-Grundlage mit Hinweisen; keine Implementierungs-/Qualitätsabnahme | 0 / 1 / 2 **neue** Findings; 13 CLOSED, 2 PARTIAL, 3 OPEN aus Erstbericht | Durch [Nachprüfung N-01/F-14](2026-11-10-review-nachpruefung-n01-f14-v1.2.0-9c020fe.md) fortgeschrieben |
| 2026-11-10 | [Nachprüfung N-01 und F-14](2026-11-10-review-nachpruefung-n01-f14-v1.2.0-9c020fe.md) | `9c020fe` | Beide Findings CLOSED; Requirements-Freigabe empfohlen, keine Implementierungs-/Qualitätsabnahme | N-01 CLOSED / F-14 CLOSED | Archiviert; PO-Freigabe am 10.11.2026 erteilt |
| 2026-11-11 | [T-01–T-03 Diagnosekonzept](2026-11-11-review-t01-t03-diagnostics-fec545c.md) | `fec545c` | Freigabefähig mit Hinweisen; 6 MINOR, 0 MAJOR, 0 BLOCKER; keine E2E-Tests ausgeführt | 0 / 0 / 6 | Bericht archiviert, [SE-Disposition](../testing/T01-T03_QE_FINDINGS_DISPOSITION.md) dokumentiert; PO-Freigabe 11.11.2026 |

## Freigabe der Requirements-Baseline v1.2.0

**Product-Owner-Entscheidung vom 10.11.2026:** Die fachliche Requirements-Baseline **v1.2.0 ist freigegeben** und wurde mit [PR #1](https://github.com/baem-oss/THEOAgent/pull/1) in `main` übernommen (Merge-Commit [`5c041389`](https://github.com/baem-oss/THEOAgent/commit/5c04138946827bc73a04e3ba266cea932027f473)). Diese Freigabe betrifft **die Requirements**, nicht Implementierung, Realtests, Produktqualität oder die noch offenen Qualitätsgrenzwerte.

Die verbleibenden Prüfpunkte bleiben nachvollziehbar, sind aber vom Product Owner **nicht** als Hindernis für die fachliche Freigabe eingestuft. Die unveränderten Berichte dokumentieren ihre jeweiligen historischen Prüfstände.

## Findings-Status nach der Nachprüfung

| ID | Reviewstatus | Kurzgegenstand |
|---|---|---|
| N-01 | CLOSED | Freigabe als Funktion in FANF-18 spezifiziert und durch T-05 prüfbar |
| N-02 | MINOR – neu | „Vorlagen“ in US-23 nicht ausdrücklich als Arbeitsfassung eingeordnet |
| N-03 | MINOR – neu | RANF-06 vermischt Formatumfang mit dem Verbot fingierter Volldokumentlektüre |
| F-01 | PARTIAL | Elf Qualitätsgrenzwerte und Testkorpora bleiben bis zur PO-Entscheidung offen |
| F-18 | PARTIAL | [Ausgangsreferenz aus THEOBald](../requirements/THEOBald_Fachstandard.md) abgelegt und gegen die SHA-256-Angabe in RANF-04 geprüft. Die verbindliche Übernahme als THEOAgent-Standard steht zur PO-Entscheidung aus. |
| F-14 | CLOSED | Kontextbezogene Lesepflicht in FANF-05 und Negativtest T-02 |
| F-16 | OPEN – MINOR | Formulierung der Datenanforderungen „zuordnen können“ |
| F-17 | OPEN – MINOR | Abgrenzung Fachregel / Qualitätsanforderung nicht explizit erläutert |

**Historische Übergabeabweichung (Nachreview):** Eine vom QE mitgeteilte externe SHA-256-Prüfsumme stimmte nicht mit dem empfangenen Bericht überein. Der Bericht wurde als empfangene Fassung archiviert; sein Git-Blob lautet `4da57bb00cc479d1e9835dabe273a0ffc1c6b5be`. **Das ist keine offene Freigabesperre und keine Autorität des QE über den Repositoryinhalt.** Maßgeblich ist die tatsächlich in GitHub abgelegte Fassung. Der Widerspruch bleibt als Transport-/Provenienznotiz dokumentiert, nicht als Anforderung zur nachträglichen Veränderung des Berichts.

## Freigabe des diagnostischen Testkonzepts T-01 bis T-03

**Product-Owner-Entscheidung vom 11.11.2026:** Das diagnostische Testkonzept **T-01 bis T-03** einschließlich der vom Software Engineer auf dem Entwicklungsbranch vorgenommenen QE-Findings-Nachbearbeitung ist **fachlich freigegeben**. Freigabegegenstand ist der Stand `1d9436c1e899413f8ba36af2f54b690e78636d8e`, einschließlich der [SE-Disposition](../testing/T01-T03_QE_FINDINGS_DISPOSITION.md). Die operative Dokumentation steht in [T01-T03_PO_APPROVAL_2026-11-11.md](../testing/T01-T03_PO_APPROVAL_2026-11-11.md).

**Abgrenzung:** Die Freigabe betrifft Testkonzept, synthetische Fixtures, Prüforakel und Protokollvorlage. Sie bestätigt **keinen** bereits ausgeführten End-to-End-Test, keine Architekturentscheidung und keine Produktqualität. Zum Zeitpunkt der Konzeptfreigabe war der Status `NOT_RUN`. Den späteren PO-Abschluss der T-02-Diagnose dokumentiert [T-02](../testing/T02_PO_CLOSURE_2026-11-11.md). Ergebnisse der DRS:KI-Erprobung stehen auf [`drs-ki-test`](https://github.com/baem-oss/THEOAgent/blob/drs-ki-test/docs/drs-ki/README.md).

Der unabhängige QE-Bericht ist als historischer Prüfbeleg **unverändert archiviert**. Seine Hinweise sind über die separate SE-Disposition nachbearbeitet; der Originalbericht bleibt ein Review des Commits `fec545c`, keine Prüfung des späteren Stands.

## Regeln für Einträge

- Archivierte Berichte werden **nicht** nachträglich inhaltlich verändert. Korrekturen werden in einem gesonderten, datierten Folgedokument festgehalten; nur das Verzeichnis wird fortgeschrieben.
- Jeder Bericht nennt, **soweit ermittelbar**, den tatsächlich geprüften Commit und die Git-Blob-Kennungen der Prüfobjekte als reine Herkunftsangaben. Der QE darf keine SHA-Werte vorgeben und keine außerhalb des Repos errechnete Prüfsumme zur maßgeblichen Projektversion erklären.
- Jeder Bericht kennzeichnet ausdrücklich, welche Tests **tatsächlich** ausgeführt wurden und welche PASS-Angaben nur berichtet sind.
- Ein grüner CI-Lauf und ein positives QE-Urteil sind keine fachliche Abnahme. Die Freigabe trifft ausschließlich der Product Owner und wird im Repository nachvollziehbar dokumentiert.
- Berichte enthalten keine Geheimnisse, keine personenbezogenen Daten und keine urheberrechtlich geschützten Volltexte.

## Freigabe der Requirements-Baseline v2.0.0 (28.11.2026)

Historischer Prüfstand: [`71a4c811`](https://github.com/baem-oss/THEOAgent/commit/71a4c811b1f682e2ec3b3200836411de8adb016e). QE-Sichtprüfung: freigabefähig, keine freigaberelevanten Mängel. PO-Freigabe erteilt am 28.11.2026; siehe [Freigabevermerk](../requirements/PO_APPROVAL_V2.0.0.md) und [Revision-3-Disposition](../requirements/v2.0.0-draft/QE-DISPOSITION-REV3.md). v1.2.0 ist damit historischer Stand. Keine Implementierungs- oder Produktabnahme; Originalberichte aus dem Chat noch nicht separat archiviert.

## AP5c, Iteration 1 (30.11.2026)

[QE-Bericht](2026-11-30-review-ap5c-iteration-1-b56b7fa.md) (geprüfter Konfigurationscommit b56b7fa; 1 Blocker / 4 Major / 4 Minor; Originalquellenprüfung NOT_RUN), [SE-Disposition](2026-11-30-AP5c-QE-DISPOSITION.md). PO freigibt O2 und O4 getrennt, keine Produktfreigabe. Historischer Bericht unverändert.

## AP01 – Modellunabhängiger Quellenzugriff (07.12.2026)

- [QE-Originalgutachten](2026-12-07-QE-GUTACHTEN_AP01_MODELLUNABHAENGIGER_QUELLENZUGRIFF.md), geprüfte Stände e078a12 / 733740a / f0cd035; empfangene Datei unverändert (Blob 88c54619559013d87a706ad9f20e097c315c68fb).
- [SE-Disposition und Arbeitsfreigabe](2026-12-07-SE-DISPOSITION_AP01.md). Separater Entwicklungsbranch, keine Produktabnahme.
