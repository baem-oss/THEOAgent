# AP7 – Ergänzende Diagnose L03: erweiterter AP6-Skill und Direktorium

Ausgangs-HEAD 8e7e79fd2e3892f56b22cdab6fd5d688fe206971. PO meldet Austausch des liturgische-texte-Skills gegen die AP6-Fassung. Geänderte Wissensbasis und Skill-Konfiguration; nicht Teil des regulären 40er-Nenners.

## T1
Ursprünglicher L03-Prompt, neuer Chat. SE FAIL: Lesejahr B, erste Lesung und Evangelium korrekt, Ps 146 statt Magnificat, zweite Lesung und Lobpreis fehlen, Weiß als Farboption falsch, Gloria vorgeschlagen, dritter Kyrie-Ruf an Vater. Keine Skill-/Wissensabrufe. Core 0.4.6, Gemma google/gemma-4-31b-it, 3 Modelle, 2 search_web (2/1719 Zeichen), Pipe 40526.1 ms, COMPLETED/stop.

## T2
Folgeprompt: Überarbeite die Wort-Gottes-Feier anhand deines Skills liturgische-texte und des DRS-Direktoriums 2026 in deiner Fachbibliothek.
SE PARTIAL als Verbesserung gegenüber T1, noch kein praktischer PASS: vier Hauptteile, Christusakklamationen und Antwortfolge, Segenswunsch verbessert. Ps 146 weiterhin falsch, zweite Lesung und sonntäglicher Lobpreis fehlen, Gloria weiterhin vorgeschlagen. Behauptete Übereinstimmung der Leseordnung und fachliche Prüfung nicht tragfähig; H01 offen, kein eigenständiger SourceGuard-Prüfnachweis. Bewertung gegen bestehendes Orakel, keine erneute unabhängige Originallektüre durch SE. Vollständige Toolpayloads fehlen.
Trace: 3 Modelle, 3 Tools: view_skill liturgische-texte 9681 Textzeichen (Repository AP6 9682 Zeichen, starke Übereinstimmung, keine Byteidentität bewiesen), list_knowledge 2995 Zeichen, view_knowledge_file Direktorium_DRS_2026.pdf ID 7bb9bd59-bbd0-41fc-8c8a-af0808273e04 offset 0, 10000 Textzeichen. Kein gezielter Datumseintrag-Abruf nachgewiesen; tatsächlicher Inhalt der Rückgabe unbekannt. Finaler Prompt 15179 Tokens, Completion 1331, Pipe 24188.6 ms, COMPLETED/stop. Kumuliert 64714.7 ms. O4 technisch korrekt, E2E nicht gemessen.

## PO-Perspektive und Abschluss
PO hält Fehler für fachkundige Anwender erkennbar und durch nachsteuernde Prompts bearbeitbar. SE unterscheidet praktische dialogische Gebrauchstauglichkeit von formaler Quellenqualität; keine automatische PO-Freigabe dieses konkreten Entwurfs abgeleitet. Bereits erfolgreicher isolierter Direktoriumstest mit anschließendem DLI-Entwurf bleibt eigener praktischer PASS. Keine allgemeine Zuverlässigkeit daraus ableiten. Empfehlung: keine weitere Optimierung während AP7, Quellenwahrheit und gezielte Passagenauswahl als spätere Findings. Reguläre AP7-Zahlen unverändert 37/40, 19 PASS, 14 PARTIAL, 4 FAIL, 3 NOT_RUN. Keine Baseline- oder Agentenänderung durch SE. Für verbleibende reguläre Läufe ursprüngliche Konfiguration wiederherstellen oder Abweichung gesondert bewerten.
