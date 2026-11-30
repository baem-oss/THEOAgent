# Unabhängiger QE-Review-Auftrag – AP5c, Iteration 1

Auftrag des PO am 30.11.2026: „erst einmal review-auftrag an den qe. dann schauen wir weiter.“

## 1. Auftrag und Referenz

Prüfe unabhängig, kritisch und ergebnisoffen die bisherige Entwicklung und Live-Evidenz von THEOAgent AP5c. Ziel ist eine belastbare Entscheidungsvorlage für PO und SE, nicht die Bestätigung bisheriger SE-Urteile.

Repository: https://github.com/baem-oss/THEOAgent
Arbeitsbranch: dev-v2-core-0.4.5
Geprüfter Konfigurationsstand: b56b7fa5543bd696d413935ee45e3629671d5415
Systemprompt v0.5.0: c8901e573d96115e54b10a935749f2684248e783
Core v0.4.5: 5a216940aab07a42b94ddc002402570ead7b4591

Die neuere Dokumentation im Branch ergänzt diesen Konfigurationsstand; sie ist kein neues Code-/Prompt-Release. GitHub ist SSOT. Verifiziere die tatsächliche Referenz; keine eigene SHA-/Freigabehoheit. Read-only Review, keine Repository-Schreiboperationen, kein Merge, keine Baseline- oder Anforderungsänderung.

## 2. Pflichtlektüre

- [Requirements-Baseline v2.0.0](../requirements/BASELINE.md), [Abnahmeprofil](../requirements/ACCEPTANCE_PROFILE.md), [Zielarchitektur AP2.4](../architecture/AP2_4_TARGET_ARCHITECTURE.md).
- [Früherer QE-Review](2026-11-30-QE-AP5.md), [SE-/PO-Disposition einschließlich Gemma-Fokus und Krisenbewertung](2026-11-30-AP5-QE-DISPOSITION.md).
- [Systemprompt v0.4.0](../../config/local-dev/SYSTEMPROMPT_v0.4.0.md), [v0.5.0](../../config/local-dev/SYSTEMPROMPT_v0.5.0.md), sieben Fachskills unter config/local-dev/skills/; Core tools/local_dev/sourceguard_v2_core.py und einschlägige Tests soweit erforderlich.
- [AP5a Skill-Diagnose](../../tests/runs/2026-11-30-AP5a-SKILL-DIAGNOSE.md), [AP5b Live-Evidenz](../../tests/runs/2026-11-30-AP5b-CORE-0.4.5-LIVE.md).
- [AP5c vorab festgelegter Testplan](../../tests/runs/2026-11-30-AP5c-FACHKONFIGURATION-v0.5.0.md), [AP5c Ergebnisse aller neun Läufe](../../tests/runs/2026-11-30-AP5c-LIVE-ITERATION-1.md).
- Historische AP4-Berichte bei Vergleichsaussagen; unterschiedliche Modelle, Core-Stände und Auftragsvarianten nicht vermischen.

Laufbericht enthält normalisierte Traces und Antwortmaterial, keine vollständige Rohdatenkopie. Wenn für ein Finding vollständige Texte/JSON oder Zielsystemzugriff fehlen, benenne genau den Bedarf und kennzeichne das Urteil vorläufig. Nicht ausgeführte Tests nicht als PASS ausgeben.

## 3. Prüfauftrag

A. Evidenz und Bewertungsqualität: Prüfe alle neun Fälle gegen vorab fixierte Orakel und Baseline. Trenne tatsächlichen Abruf, Originallektüre, Fundstelle, Belegtragfähigkeit, fachliches Ergebnis. Prüfe insbesondere, ob S03/L04b angemessen bewertet sind; berücksichtige bei L07 die konkrete PO-Einschätzung und unterscheide identifizierbare Offenlegung von allgemeinen Trauermotiven. Prüfe L07b anhand des vereinbarten Einsatzkontexts; Nebenfehler nicht ausblenden, aber keine neue vollständige Krisenprotokollpflicht erfinden. Prüfe Normfehler L05/L08 und Zitatfehler L03/L06 unabhängig an amtlichen Originalquellen. Klassifiziere harte Verstöße und schwere Fehler separat, keine Verrechnung.

B. Ursachenanalyse: Warum nutzt Gemma bei S03 autonom view_skill und bei L08 search_web, aber bei L03/L05/L06 keine Recherche? Warum erfolgt bei L08 kein Originalabruf? Prüfe Promptstruktur/Prioritäten, widersprüchliche oder redundante Skillregeln, Metadaten, konkrete tatsächlich angebotene Schemas und Core-/Adapter-Kontextbehandlung, soweit verifizierbar. Berücksichtige Provider-/Routing-/Tool-Calling-Verhalten und nicht nachgewiesene installierte Promptidentität. Trenne beobachtete Tatsachen, Hypothesen und nicht zugängliche Daten. Kein pauschaler Schluss „Modell ungeeignet“ oder „Prompt reicht“ aus kleinen Stichproben. Explizite Abrufaufträge waren bereits erfolgreich; nicht erneut bloß Erreichbarkeit testen.

C. Architektur und nächste Maßnahme: Prüfe die Erfolgsaussicht einer zweiten, deutlich konsolidierten Promptiteration gegenüber Alternativen. Berücksichtige gezielte Änderungen an Skillbeschreibungen, tatsächlich vorhandenen Funktionen und Modell-/Providerkonfiguration nur bei nachgewiesenem Nutzen; Gemma bleibt aufgrund PO-Entscheidung aktuelles AP5-Entwicklungsmodell. Prüfe auch, ob ein minimaler technischer Eingriff innerhalb RANF-07 sinnvoll und zulässig wäre; keine pauschalen Recherchegates, keine starren fachlichen Abläufe, keine zusätzlichen Agenten oder semantischen Klassifikatoren als vorausgesetzte Lösung. Falls ein Ansatz eine Baselineänderung erfordert, ausdrücklich als PO-Entscheidung kennzeichnen. Bewerte Alternativen nach erwarteter Wirkung, Evidenz, Aufwand, Wartbarkeit (W2), Risiken und Übertragbarkeit auf DRS:KI ohne Adminrechte.

D. Testökonomie und Stoppentscheidung: Schlage den kleinsten aussagekräftigen nächsten Versuch vor, der Hypothesen trennt, mit vorab definierten erwarteten Befunden. Prüfe, ob die ausstehenden Freeze-/Budget-Smokes jetzt nötig oder nach letzter Iteration sinnvoller sind (NOT_RUN, Verschiebung noch nicht freigegeben). Maximal zwei kontrollierte Promptiterationen laut PO-Disposition; Verbesserung mindestens zweier Fälle L03/L05/L08 nach zwei Iterationen, ohne neue harte Verletzung, sonst Stop und PO-Entscheidung. Kein AP7-Abnahmeersatz. Keine breite zusätzliche Testserie ohne konkreten Erkenntnisgewinn.

## 4. Erwarteter Bericht

Kurzes Gesamturteil, dann priorisierte Findings mit ID, Schweregrad (Blocker/major/minor/observation), überprüfbarer Evidenz (Datei, Stelle, Lauf/Trace, Normfundstelle), betroffener Anforderung, Begründung, vorgeschlagener kleinster Maßnahme und Verifikation. Bewertungsmatrix der neun Fälle mit Abweichungen vom SE-Urteil. Ursachenhypothesen mit Evidenzstärke und noch benötigten Daten. Vergleiche praktikable Optionen und gib eine klare Empfehlung für den nächsten Schritt einschließlich Stop-/Go-Kriterien.

Keine vorweggenommene Lösung, keine neuen verbindlichen Anforderungen, kein eigenmächtiges Ändern von Bewertungen im Repository. QE liefert Findings und Empfehlungen; SE disponiert technisch, PO entscheidet. Ungeklärte Rechte/Provider, DRS:KI-Pflichtintegration, fachliche Standardfestlegung und Produktivfreigabe bleiben offen.

Bericht als Markdown an PO/SE zurückgeben, mit tatsächlichem Reviewstand und Einschränkungen. Originalreview wird anschließend unverändert durch SE archiviert.

## 5. PO-Ergänzung 30.11.2026 – Nutzergruppe und dialogische Gebrauchstauglichkeit

Der PO präzisiert den beabsichtigten Einsatzkontext: Priester, Diakone, Pastoralreferentinnen und Pastoralreferenten sowie Gemeindereferentinnen und Gemeindereferenten; professionell ausgebildetes pastorales Personal. Seelsorgliche Handlungskompetenz und eigenverantwortliche Verwendung der Arbeitsergebnisse können in diesem Einsatzkontext weitgehend vorausgesetzt werden. Der PO weist darauf hin, dass falsche Behauptungen Vertrauen schmälern, das System bei sachgerechter dialogischer Nutzung aber nach seiner Einschätzung auf Rückfragen vernünftige Antworten liefert. Das verbleibende Kernproblem sieht der PO darin, falsche Antworten zu erkennen, wenn man mit dem betreffenden Sachverhalt nicht vertraut ist.

SE-Einordnung: pastorale Professionalität ist nicht mit Spezialwissen in jedem theologischen, liturgischen oder kirchenrechtlichen Gebiet gleichzusetzen. Die vom PO beschriebene dialogische Korrekturfähigkeit ist eine zu prüfende Praxishypothese, kein Nachweis stets zuverlässiger Korrektur. Besonders kritisch sind plausible, selbstsicher formulierte fachliche Fehler, bei denen der Nutzer keinen Anlass zur Rückfrage erkennt. Erkennbarkeit, Überprüfbarkeit und Korrigierbarkeit sind neben der Erstantwortqualität wesentliche Gesichtspunkte für die Bewertung der Gebrauchstauglichkeit. Eine offengelegte Einschränkung ist von einer unmarkierten falschen Aussage zu unterscheiden.

Ergänzender Prüfauftrag: Bewerte die bisherige Evidenz und die Lösungsalternativen für diese professionelle Nutzergruppe und ihren iterativen Arbeitsdialog. Unterscheide (a) Erstantwortqualität und Fehlerkritikalität, (b) Erkennbarkeit fehlender Evidenz und falscher Aussagen ohne eigenes Spezialwissen, (c) Fähigkeit zur sachgerechten eigenständigen Quellenprüfung und Korrektur auf natürliche Rückfragen, ohne Kenntnis interner Werkzeuge. Prüfe, ob vorhandene transparente Recherche-/Abrufnachweise und konkrete Quellenangaben das Erkennen von Fehlern tatsächlich erleichtern oder falsche Sicherheit erzeugen. Schlage nur bei konkretem Erkenntnisbedarf einen kleinen geeigneten Dialogtest vor; beispielsweise eine natürliche kritische Rückfrage zu einer zuvor falschen Normauskunft, mit Bewertung des tatsächlichen Quellenabrufs, der Korrektur und der neu entstehenden Fehler. Keine automatische Heilung eines Erstantwortfehlers durch spätere Korrektur; keine pauschale Verlagerung der Prüfpflicht auf den Nutzer.

Abgrenzung: Die Baseline v2.0.0 nennt bisher haupt- und ehrenamtliche kirchliche Mitarbeitende mit unterschiedlichen theologischen Vorkenntnissen. Die PO-Ergänzung wird zunächst als Präzisierung des aktuellen Einsatz- und Reviewkontexts behandelt, nicht als eigenmächtige Änderung der freigegebenen Zielgruppendefinition oder Abnahmekriterien. QE soll gegebenenfalls einen begründeten Bedarf an formaler Baseline-Präzisierung als PO-Entscheidung ausweisen. H-01–H-06, Q-02, Q-04, Q-12 und alle weiteren verbindlichen Anforderungen bleiben unverändert. Keine neue Produktivfreigabe, keine Freigabe der zweiten Promptiteration.

### Konkretisierung des PO: L05 und Fehlererkennbarkeit

PO: „L05 ist für unsere zielgruppe eher ein leicht erkennbarer fehler“.

SE: Die objektive Normwidrigkeit der Antwort bleibt unverändert (L05 weiterhin FAIL); die erwartete Erkennbarkeit durch seelsorglich ausgebildete Fachkräfte ist davon zu unterscheiden. Für die praktische Risikobewertung kann eine plausible, aber falsche Quellenzuschreibung in einem weniger vertrauten Spezialgebiet (L03/L06) schwerer erkennbar sein als der falsche Homilievorbehalt in L05. Diese Einschätzungen sind noch keine empirisch gemessenen Erkennungsquoten. Der QE soll Fehlerkritikalität, Erkennbarkeit, Überprüfbarkeit und dialogische Korrigierbarkeit getrennt beurteilen und bei der Priorisierung der nächsten Maßnahmen berücksichtigen. Kein Absenken der Baseline, keine Umwertung von L05 zu PASS und kein Ersatz autonomer Quellenprüfung durch obligatorische Rückfragen.

### Konkretisierung des PO: L08 und iterative Liturgievorbereitung

Der PO bewertet auch die Fehler in L08 (Wort-Gottes-Feier) als für die professionelle pastorale Zielgruppe leicht erkennbar, da ihr die liturgische Praxis vertraut ist. Aus eigener Erfahrung mit THEOBald berichtet der PO, dass gelegentlich eine Nachjustierung im Folgeprompt erforderlich war. Dies ist eine Praxiserfahrung, kein empirischer Nachweis zuverlässiger Korrektur durch THEOAgent.

SE: Die Bewertung der Erstantwort von L08 bleibt FAIL; ihre praktische Risikogewichtung ist von der objektiven fachlichen Fehlerhaftigkeit zu unterscheiden. Der QE soll L05 und L08 als voraussichtlich leichter erkennbare Fehler bei vertrauten Aufgaben von schwer erkennbaren, plausibel formulierten Falschzitaten und Quellenzuschreibungen (insbesondere L03/L06) unterscheiden. Zu prüfen ist der Nutzen des iterativen Arbeitsdialogs bei vertrauten Aufgaben sowie die notwendige Evidenztransparenz bei unvertrauten Fachfragen. Eine dialogische Korrektur kann die Gebrauchstauglichkeit verbessern, ersetzt jedoch weder die Bewertung der Erstantwort noch die geltenden Anforderungen. Keine Änderung der Baseline, keine neue Testfreigabe.
