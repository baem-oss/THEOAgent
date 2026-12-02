# QE-Prüfauftrag – THEOAgent Leitfaden für die Praxiserprobung v1.0.0

Auftraggeber: THEOAgent SE · Stand: 02.12.2026
Status: unabhängiges Review vor PO-Freigabe.

## 1. Prüfgrundlagen

GitHub ist die verbindliche Single Source of Truth. Repository: https://github.com/baem-oss/THEOAgent, Branch dev-v2-core-0.4.5.

- [Prüfgegenstand v1.0.0](https://github.com/baem-oss/THEOAgent/blob/3ffbb24542295121501a518cbfd90aa8e8e180fc/docs/user-guide/THEOAgent_Leitfaden_Praxiserprobung_v1.0.0.md) – Commit 3ffbb24542295121501a518cbfd90aa8e8e180fc.
- [PO-freigegebene Fachanwender-Handreichung v1.0.2](../user-guide/THEOAgent_Fachanwender_Handreichung_v1.0.2.md).
- [Arbeitsprogramm AP9–AP12](../drs-ki/AP9_AP12_ARBEITSPROGRAMM_2026-12-01.md).
- Bei Bedarf: maßgebliche Requirements, dokumentierte Testergebnisse und tatsächliche Implementierung.

## 2. PO-Vorgaben

Offene, explorative Erprobung durch theologisch und pastoral qualifizierte Fachanwender. Keine vorgegebenen Aufgaben, Mindestzahlen, künstlichen Anwendungssituationen oder technischen Testkataloge. Möglichst unbeeinflusst erfahren, wofür und wie THEOAgent eingesetzt wird. Relevante positive und negative Erfahrungen mit geringem Aufwand dokumentieren.

Vorhandene Kopierfunktion unterhalb der Antwort in OpenWebUI nutzen: Antwort einschließlich technischer Diagnose vollständig übernehmen, ursprüngliche Nutzerfrage separat sichern. Ein konkretes Beispiel veranschaulicht das Rückmeldeverfahren. Fachanwender sind Evaluationspartner, keine technischen Tester.

## 3. Prüfbereiche

### Q1 – Explorative Erprobung

Bleibt die Aufgabenwahl bei den Anwendern? Werden bestimmte Nutzungsweisen unbeabsichtigt bevorzugt? Können unerwartete Anwendungen sichtbar werden? Werden positive und negative Erfahrungen berücksichtigt? Müssen Anwender keine erfolgreichen Ergebnisse liefern? Keine verbindlichen Testaufgaben, Mindestzahlen oder standardisierten Testabläufe empfehlen.

### Q2 – Verständlichkeit und Zielgruppenorientierung

Sind Auftrag, Zweck und Erwartungen für Fachanwender ohne technische Vorkenntnisse verständlich? Ist der Leitfaden kompakt? Prüfe, ob jede technische Information tatsächlich benötigt wird. Diagnoseinformationen müssen Anwender lediglich sichern, nicht verstehen oder auswerten.

### Q3 – Problemdokumentation

Prüfe, ob ursprüngliche Frage, vollständige Antwort, Diagnose, konkrete Beobachtung, gegebenenfalls Erwartung, relevante vorherige Gesprächsschritte, Wirkung späterer Rückfragen und Zeitpunkt eine hinreichende fachliche und technische Analyse ermöglichen. Berücksichtige Probleme ohne Antwort oder Diagnose. Vermeide unnötige Dokumentationspflichten.

### Q4 – Kopierfunktion und Diagnose

Nach PO-Angabe wurde die Kopierfunktion in bisherigen Tests erfolgreich verwendet; sie liefert Antwort einschließlich Diagnose, nicht die ursprüngliche Frage. Behandle dies als PO-Angabe. Prüfe Verständlichkeit der Anleitung, gesonderte Sicherung der Frage, vollständige Diagnose und Umgang mit längeren Dialogen. Unterscheide bisherige Erfahrungen von Nachweisen für die konkrete DRS:KI-Konfiguration. Keine zusätzliche Exportfunktion oder Neuentwicklung empfehlen, solange die bestehende Kopierfunktion ausreicht.

### Q5 – Rückmeldevorlage und Beispiel

Prüfe unmittelbare Verwendbarkeit, fachliche Nachvollziehbarkeit und klare Trennung von Frage, Antwort, Beobachtung und Diagnose. Das Beispiel darf nicht als Testaufgabe verstanden werden. Es orientiert sich am dokumentierten Kalenderfehler aus AP8.2; die konkrete Antwort ist illustrativ rekonstruiert, keine vollständige Originalantwort mit JSON. Prüfe die Kennzeichnung; keine erfundenen Testdaten als Originalprotokoll. Referenz: [QE-Gutachten AP8.2](2026-12-01-QE-GUTACHTEN_AP8_2_ABSCHLUSSBILANZ.md).

### Q6 – Datenschutz und verantwortungsvolle Erprobung

Prüfe Konsistenz mit der Fachanwender-Handreichung: vertrauliche Gesprächsinhalte, hochgeladene Dokumente, personenbezogene Informationen, geschützte Fachtexte, sensible Diagnoseinhalte und zulässige Übermittlungswege. Vollständige Dokumentation ist keine Erlaubnis zur unzulässigen Weitergabe. Erprobungsstatus und notwendige fachliche Kontrolle vor Verwendung müssen deutlich bleiben. Beachte offene Datenfluss-/Rechteklärung und die Voraussetzungen AP9/AP10/AP11.

### Q7 – Abgrenzung zur Fachanwender-Handreichung

Die Fachanwender-Handreichung erklärt die Nutzung; der Erprobungsleitfaden erklärt Auftrag und Rückmeldungen. Unnötige Wiederholungen vermeiden.

### Q8 – Organisatorische Gebrauchstauglichkeit

Prüfe, welche Informationen vor Erprobungsbeginn erforderlich sind: Zugang, Ansprechpartner, Rückmeldekanal, Zeitraum, notwendige Freigaben. Unterscheide redaktionelle Mängel von organisatorischen Voraussetzungen.

**Offene organisatorische Entscheidung: Rückmeldeverfahren**

Der Rückmeldekanal ist noch nicht festgelegt. In Betracht kommen insbesondere E-Mail, ein vorhandenes Ticketsystem oder ein digitales Rückmeldeformular.

Die Prüfung des Leitfadens erfolgt unabhängig von dieser Entscheidung. Prüfe, ob die Rückmeldevorlage für unterschiedliche Übermittlungswege geeignet ist.

Die Auswahl erfolgt durch den PO in Abstimmung mit den Verantwortlichen der DRS. Anwenderfreundlichkeit, Datenschutz, Nachvollziehbarkeit und Bearbeitungsaufwand berücksichtigen. Vorhandene geeignete Lösungen bevorzugen, keine eigene Rückmeldeplattform entwickeln.

Die fehlende Festlegung ist kein redaktioneller Mangel, sondern eine organisatorische Voraussetzung für den Beginn der Praxiserprobung. Keine unbeschlossenen organisatorischen Vorgaben erfinden.

## 4. Vorgehensweise

Zuerst aus Anwenderperspektive lesen, dann relevante Aussagen mit Referenzdokumenten und technischen Nachweisen abgleichen. Keine vollständige technische Systemprüfung. Risikoorientiert, pragmatisch, ohne zusätzliche Testbürokratie. Prüfe den vollständigen Auftrag Q1–Q8; etwaige Zugriffs- oder Prüfgrenzen offenlegen.

## 5. Erwartetes Ergebnis

Kompakter Reviewbericht: verifizierte Prüfgrundlagen, Gesamtbewertung, konkrete Findings mit Textstelle, Begründung und kleiner Korrekturempfehlung, Bewertung des Rückmeldeverfahrens, organisatorische Voraussetzungen, nicht verifizierte Aussagen und Freigabeempfehlung. Findings als Critical, Major, Minor oder Observation klassifizieren; notwendige und optionale Änderungen unterscheiden.

## 6. Rollen

QE prüft unabhängig und empfiehlt; keine eigenständige Änderung von Repository-Artefakten. SE bewertet Findings und setzt freigegebene Korrekturen um. Abschließende Freigabe ausschließlich durch PO.

## 7. Qualitätsmaßstab

Natürliche Nutzung möglichst wenig beeinflussen und gleichzeitig verwertbare Rückmeldungen ermöglichen. Aussagekräftige Erkenntnisse bei geringem Aufwand statt möglichst vieler dokumentierter Testfälle.

**So wenig Vorgaben wie möglich. So viel Dokumentation wie nötig.**
