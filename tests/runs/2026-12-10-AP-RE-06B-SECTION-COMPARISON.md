# AP-RE-06b – Abschnittsvergleich aller Retrieval-Varianten
Stand 10.12.2026. Grundlage: PO-Terminalausgabe der vorhandenen Top5-Ranglisten (64 ungeklärte Anfrage-Chunk-Paare, dedupliziert je Query); AP-RE-06a und eingefrorene Goldgruppen. Keine neue Modellinferenz, keine Änderung an Corpus, Gold, produktiven Komponenten oder Requirements-Baseline. SE las die gelieferten Texte; ergänzender Abgleich von C00202 und C01498 mit lokal bereitgestelltem Böttigheimer-MD-Archiv. Original-PDF/EPUB nicht erneut vollständig gelesen. Geschützte Texte und personenbezogene EPUB-Metadaten bleiben außerhalb des Repositories.

## Bewertungsregeln
Auf Abschnittsebene genügt ein fachlich geeigneter Abschnitt, nicht eine bestimmte Seite/Chunk-ID. Direkter Treffer: bisher geprüfte Goldpassage oder Textausschnitt, der die Frage substanziell behandelt bzw. nachweislich in einem geeigneten Abschnitt liegt. Eindeutiger Navigationshinweis: beispielsweise Inhaltsverzeichnis mit konkreter Zielüberschrift oder Kapitelkopf mit eindeutigem Normbereich; gesondert ausgewiesen, weil Öffnen der Zielstelle noch nicht getestet. Teilbezug, bloßer Dateiname, benachbarte andere Norm, historische Fundstelle ohne hinreichenden Geltungskontext und bloße Begriffserwähnung zählen nicht als direkter Treffer. Einmalige fachliche SE-Bewertung, keine unabhängige Annotation; bei EPUB-Alternativtreffern inhaltliche Eignung aus den gelieferten Auszügen, genaue Kapitelposition nicht durch erneute Originallektüre verifiziert.

## Neue positive Zuordnungen und Grenzfälle
- RE05: E5 C02583 (Rang5) bezeichnet ausdrücklich das Kapitel Spender der Taufe mit Link zum Bereich Can. 861–863. Navigation, nicht der geforderte Canon selbst. Andere Canones, auch 862/863, werden für die explizite Anfrage nach 861 nicht als direkte Treffer gewertet.
- RE06: normalisiertes BM25 C03082 (Rang3) enthält eine historische Nottauf-Aussage innerhalb eines gemischten Textabschnitts, ohne überprüften Geltungskontext. C02585/C02582 behandeln andere Voraussetzungen; kein verifizierter geeigneter Normabschnitt in Top5. Teiltreffer.
- RE08: MiniLM Top5 enthält andere Beichtnormen/Priestertum, nicht die einschlägige Norm zum Gebrauch von Beichtwissen.
- RE09: C05119 beschreibt die Verfehlung der Textgesamtaussage (MiniLM, MiniLM-RRF, normalisiertes RRF); C05027 ergänzt den Kontextbezug, C05259 erläutert eine Vermeidungsstrategie. C05017 (E5 Rang4) erläutert den Mechanismus der Verfehlung der zentralen Textaussage. Als fachlich geeignete Alternativabschnitte bewertet. C04924/C04925 sind eindeutige Inhaltsverzeichnis-Hinweise zum eigentlichen Abschnitt (Navigation); C05757 erwähnt die Sprungbrett-Predigt im Andachtskontext, ohne sie hinreichend zu erläutern (Teiltreffer). BM25 und E5-RRF finden C05757, E5-RRF zusätzlich den eindeutigen Inhaltsverzeichnis-Hinweis. Norm-RRF hat sowohl C05119 als auch C04925.
- RE10: C04981 erläutert substanziell die innere Zielrichtung des Bibeltextes und ihre Überführung in die Predigtzielsetzung; BM25, E5, MiniLM-RRF, E5-RRF, normalisiertes BM25 und normalisiertes RRF. MiniLM Top5 liefert keinen ausreichend geeigneten Abschnitt.
- RE12: C00202 (BM25, MiniLM-RRF, normalisiertes BM25, normalisiertes RRF) gehört zum Schluss von Grundlegung, 2.1 c) 2) Thomas von Aquin: Vernunftgründe und behandelt die Notwendigkeit der Offenbarung hinsichtlich des Heilsziels; im MD-Archiv abgeglichen. C01498 (MiniLM Rang4) gehört zu Offenbarungsthema in der Neuzeit, 1.1 b) Instruktionstheoretisches Offenbarungsverständnis; im MD-Archiv folgt die Darlegung von natürlicher, offenbarter und vollendeter Gotteserkenntnis sowie Heilsbestimmung. Als geeigneter Abschnitt gewertet, auch wenn der Chunk selbst nicht die gesamte Aussage enthält. C01514 (normalisiertes BM25/RRF) liegt außerdem im zuvor als geeignet identifizierten Abschnitt 1.2 b). Keine pauschale Gleichsetzung fremder theologischer Positionen mit kirchlicher Lehre.

## Ergebnis Top5
Direkt bedeutet hier fachlich geeigneter Text-/Abschnittstreffer auf Grundlage der verfügbaren Auszüge und bekannten Referenzen; Navigation ist eine zusätzliche Kategorie für bislang nicht direkt erfolgreiche Queries. Keine vollständige Top10-Neubewertung (nur ungeklärte Top5 wurden ausgegeben).

| Variante | Vorher bekannte Treffer | Direkte Abschnittstreffer | zusätzliche Navigation | verbleibend nicht nachgewiesen |
|---|---:|---:|---:|---|
| BM25 | 5/8 | 7/8 | 0 | RE09 |
| MiniLM | 3/8 | 5/8 | 0 | RE05, RE08, RE10 |
| E5-small | 5/8 | 7/8 | 1 | RE05 nur Navigation |
| MiniLM-RRF | 4/8 | 7/8 | 0 | RE05 |
| E5-RRF | 6/8 | 7/8 | 1 | RE09 nur Navigation |
| BM25 normalisiert | 5/8 | 7/8 | 0 | RE06 |
| RRF normalisiert (BM25-30 + E5-10) | 5/8 | 8/8 | 0 | – |
| Cross-Encoder 256 | 8/8 | 8/8 | 0 | – |

Die Ergebnisse sind fachlich begründete explorative Bewertungen, keine verifizierten Live-Werkzeugaufrufe und kein Nachweis vollständiger Quellenlektüre. RE09-Alternativen sind bei RRF normalisiert insbesondere anhand C05119 als fachlich passend bewertet; Originalabschnitt noch nicht unabhängig verifiziert. Die ursprünglichen Chunk-Metriken bleiben unverändert. RE07 umfasst mehrere Normen; Section Hit allein prüft keine vollständige Evidenz.

## Empfehlung
Kein zusätzlicher Cross-Encoder als zwingender Architekturbaustein aus diesem Pilot ableitbar. Normalisiertes RRF erreicht denselben beobachteten Section Hit@5 wie der Cross-Encoder. E5 allein erreicht 7/8 direkte Hits plus eindeutigen Navigationshinweis für die explizite Norm. Zuerst E5 und vorhandene deterministische Quellenwerkzeuge (insbesondere list/grep/view bei konkreten Normen/Quellen) auf unabhängigen Fällen prüfen; natives OpenWebUI-Retrieval und tatsächliche Originalabschnittsöffnung gesondert nachweisen. Falls die einfache Variante nicht ausreicht, normalisierte hybride Kandidatengewinnung und Rangfusion als nächste Vergleichsstufe, Cross-Encoder nur bei nachweisbarem Zusatznutzen. MiniLM bleibt Vergleichsbaseline. Kein nachgewiesener Anlass für PDF-MD-Umstellung oder allgemeines Rechunking. Keine Produktionsfreigabe. 
