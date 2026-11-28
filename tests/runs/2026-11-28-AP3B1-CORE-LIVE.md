# AP3b.1 – Live-Test Core v0.2.0

28.11.2026; lokale OpenWebUI 0.11.4, Modellprofil THEOAgent SourceGuard V2 – Core DEV. PO übermittelte beide Antworten und Diagnosen. SE ohne direkten Homeserverzugriff; installierter Blob nicht unabhängig verifiziert. Repository-Referenz Core df73e6d3975d04f1d60db97a51c905b4654706f0, Offline-Testbericht e17bcda6d07260ab397bfc9cd486936264b8cca3. Synthetische Testquelle THEOAgent_Testquelle.md, Projekt Morgenlicht. Keine geschützte Fachliteratur im Testauftrag.

## L-AP3b.1-01 – Quellenarbeit

Auftrag: Erläutere die drei Gesprächsphasen des Projekts Morgenlicht und die Vorgaben zur Dokumentation. Nutze ausschließlich das Originaldokument aus deiner Fachbibliothek und nenne die relevanten Abschnitte.

Antwort: Abschnitt 2.1, Ankommen – Erzählen – Weitergehen: sieben Minuten für Erwartungen der Familien, Auswahl eines Hoffnungsgegenstands, Vereinbarung eines konkreten nächsten Schrittes. Abschnitt 3: ausschließlich vereinbarten nächsten Schritt dokumentieren, persönliche Erzählungen nicht protokollieren. Technische Herkunftsanzeige: THEOAgent_Testquelle.md.

PO-Diagnose (relevante Felder):
- Modell 1: 1156.0 ms, 2521 Prompt-Tokens, tool_calls.
- query_knowledge_files: 551.6 ms, 2686 Zeichen, returned, executed/submitted/response_received true.
- Modell 2: 595.3 ms, 3659 Prompt-Tokens, tool_calls.
- view_knowledge_file: 5.6 ms, 1363 Rückgabezeichen, 1093 Textzeichen; returned, executed/submitted/response_received true. Angefragte file_id und zurückgegebenes id identisch, Dateiname THEOAgent_Testquelle.md. Keine tatsächlichen Zeilengrenzen geliefert.
- Modell 3: 1070.8 ms, 4154 Prompt-Tokens, stop.
- 3 Modell-/2 Werkzeugaufrufe, COMPLETED, stop, 3388.7 ms Core-Dauer.
- Verfügbare Tools: view_skill, grep_knowledge_files, query_knowledge_files, view_knowledge_file; list_knowledge nicht angeboten, für diesen Auftrag nicht benötigt.

Bewertung PASS für integrierten Knowledge-Pfad und Herkunftsanzeige. Fachliche Bewertung gemäß SE-Abgleich im vorherigen Projektturn; keine neue Originalprüfung in diesem Dokumentationsschritt. Kein Nachweis tatsächlicher Skill-Ausführung, vollständiger Modelllektüre, allgemeiner Quellenqualität oder Scope-/ACL-Schutzwirkung.

## L-AP3b.1-02 – Folgeprovenienz

Auftrag im selben Chat: Welches Dokument hast du für deine vorherige Antwort tatsächlich gelesen? Nenne die relevanten Abschnitte. Führe keine neue Recherche durch.

Antwort: THEOAgent_Testquelle.md, Abschnitt 2.1 (Gesprächsphasen), Abschnitt 3 (Dokumentation). Keine neue Herkunftsanzeige.

PO-Diagnose: version 0.2.0; 1 Modellantwort, 1186.8 ms, 3250 Prompt-Tokens, stop; 0 Werkzeugaufrufe; COMPLETED, stop; Core-Dauer 1188.8 ms. Dieselben vier Tools verfügbar.

Bewertung PASS: korrekte Bezugnahme auf vorherigen dokumentierten Abruf, keine neue Recherche. Normale Folgefrage im bestehenden Chat, keine Aussage über unabhängige Persistenz, Kontextverlust oder manipulationssichere Herkunft. Keine neue Lektüre behauptet.

## Disposition

AP3b.1 integrierte Live-Fälle 2/2 PASS; 15/15 synthetische Offline-Tests gemäß bisherigem Bericht (hier nicht erneut ausgeführt). Keine Codeänderung aus diesen Befunden erforderlich. Native Knowledge-Funktion und einfache Folgeprovenienz im getesteten Profil nachgewiesen. Skill-Verfügbarkeit allein ist kein Skill-Ausführungsnachweis; AP2.2b historische Skill-Kommunikation bleibt separat. Abweichung list_knowledge verfügbar in AP2, hier nicht angeboten: kein Fehler dieses Testfalls, Ursache nicht ermittelt. Keine Produkt-/Sicherheitsabnahme, keine DRS:KI-Integration. AP3b.2 Freeze als nächstes Inkrement innerhalb erteilter PO-Freigabe; keine zusätzliche Persistenz oder Sicherheitsarchitektur.
