# SourceGuard 0.4.8 – Lokale Live-Erprobung und PO-Entscheidung

Stand: 12.12.2026. Entwicklungskandidat, keine fachliche Abnahme oder Releasefreigabe. Referenz: [Offline-Regression](2026-12-12-SOURCEGUARD-0.4.8-OFFLINE.md), [historische Problemfälle](2026-12-11-AP-RE-09-PROBLEMFAELLE.md). Getesteter Core 2ec83a0b337479e8053d6a0919a8eddf4a93a72d, Blob 53a7c75961c5443159119db87c2ee478e15108e7. Installationshelfer 55087ca443f5c5fa6c0c02ff92a0478ebedb6433. PO meldet UPDATE PASS nach Ausführung auf Homeserver; vollständige Installationsausgabe und Backup-Pfad nicht übermittelt. Kein direkter SE-Serverzugriff.

## Live-Ergebnisse

Profil THEOAgent Gemma Thinking, laut Testvorgabe neue Chats, E5-small, Hybrid aus, Web an. Beide Diagnosen zeigen Core 0.4.8, completion_review_enabled=true, gemeldetes Modell google/gemma-4-31b-it, native_enabled=true, web_enabled=true, sieben akzeptierte Tools, INPUT_BYTES=500000, MAX_RESULT_CHARS=200000, MAX_OUTPUT_TOKENS=4096, final_with_schemas=false. Keine unabhängige Prüfung der tatsächlichen Chat-Isolation oder globalen RAG-Konfiguration.

| Fall | Modell-/ausgeführte Toolaufrufe | Dauer | Abschlusskontrolle | Ergebnis |
|---|---:|---:|---|---|
| Kranemann K-04c | 11/9 | 54.5121 s | nicht ausgelöst | FAIL, INCOMPLETE/serialized_tool_call, prior_reason=budget |
| WGF L08 | 4/3 | 90.5950 s | started/search_without_document_read; source_text_delivered=false | FAIL, trotz COMPLETED/stop |
| Kreative Fürbitten, Negativkontrolle | nicht ausgeführt | – | – | NOT_RUN; PO entschied vor Durchführung |

### Kranemann

Unveränderter Auftrag aus AP-RE-09. Ein query (5598 Zeichen), vier grep (7180/4621/245/6899 Zeichen), vier view_knowledge_file (AK-Theologie-Gesamt.pdf, Datei-ID fdb4ed9a-a0e1-4003-acc2-d4c4e90049f3; angefragte Startzeilen 93467/93567/93619/93624; Textzeichen 2483/4205/3324/3324). Alle neun regulär übermittelt. Ein weiterer identischer view-Aufruf vor Ausführung abgelehnt (duplicate). Nicht nachgewiesen, ob die relevanten Abschnitte wirklich getroffen oder fachlich richtig ausgewertet wurden. Nach zehn regulären Modellrunden Abschluss ohne Schemas, serialisierter Werkzeugaufruf erkannt; keine fachliche Antwort. Historischer Fehlermodus bereits in AP5b dokumentiert. Keine Aussage über Wirkung der neuen Kontrolle, da kein Auslöser. Kein Nachweis eines kausalen Zusammenhangs mit 0.4.8. Keine Erhöhung des Budgets.

### Wort-Gottes-Feier

Unveränderter L08-Auftrag (13.12.2026, DRS, vollständige WGF mit Einführung, Kyrie, vier Fürbitten). Zwei übermittelte Skills liturgische-texte (10438 Textzeichen) und hermeneutik (5032), eine Websuche (1855 Zeichen), kein view/fetch. Nach erster regulärer Stop-Antwort wurde die zusätzliche Phase ausgelöst. Letzte Modellrunde 20679.5 ms, stop, keine weiteren Werkzeuge. Ausgegeben wurde nur ein interner Prüfbericht statt der angeforderten Feier; behauptet Lesejahr A statt B, verweist auf falsche Lesungen und begründet Gloria pauschal mit Gaudete. Unbegründeter Status Freigabefähig. Die interne Kandidatenantwort vor Nachsteuerung ist nicht verfügbar; daher keine Bewertung ihrer Vollständigkeit bzw. ihrer konkreten Unterschiede zur endgültigen Ausgabe. Nachsteuerung technisch PASS (Trigger, einmalige Modellrunde, korrekte technische Quellenstatusanzeige); fachliche Wirkung und Auftragserfüllung FAIL. Kein Beleg, dass eine Änderung der internen Fortsetzungsform den Fehler lösen würde. Historischer Vergleich: AP-RE-09 L08 124.7175 s, ebenfalls FAIL, aber vollständiger wirkender, fachlich falscher Feierentwurf. Keine kontrollierte Latenz-/Modellvergleichsstudie.

## Entscheidung

PO im Chat am 12.12.2026: "wir deaktivieren die abschlusskontrolle". SE setzt als Zielkonfiguration ENABLE_COMPLETION_REVIEW=false im lokalen Gemma-Thinking-Profil fest; Core 0.4.8 kann unverändert verbleiben, da die optionale Funktion deaktivierbar und standardmäßig aus ist. Kein Downgrade, keine neue Nachsteuerung, keine weitere Testserie zu dieser Option. Negativkontrolle bleibt NOT_RUN; damit keine Live-Aussage zu Q-07. Code und frühere Berichte bleiben aus Gründen der Nachvollziehbarkeit erhalten. Kein Merge nach main oder Praxiserprobung. E5, deaktivierte Hybrid-Suche, Prompt, Skills, Wissensbasis, Tools, übrige Valves bleiben unverändert.

Umsetzung: PO ändert die Valve lokal über OpenWebUI (Pipe theoagent_sourceguard_v2_core_dev_clonegpt_clone). Tatsächliche Deaktivierung und Verifikation noch offen, keine Behauptung einer serverseitigen Änderung durch SE. Bei nächster regulärer Diagnose completion_review_enabled=false kontrollieren; kein weiterer fachlicher Test allein dafür erforderlich. Die ursprünglichen Qualitätsprobleme bleiben bestehen. Die optionale Abschlusskontrolle hat keinen praktischen Nutzen nachgewiesen; keine Empfehlung zur Übernahme in die DRS:KI-Erprobung. 
