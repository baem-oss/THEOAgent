# AP3b.2 – Freeze und gezielte Revision: Offline-Test v0.3.0

29.11.2026. PO-Freigabe AP3b.2 im Projektchat. Ausgangsstand dev-v2 2ab0d83e6df408e4c60068eff545d1dee35b8b35. Architektur AP2.4 Rev.3 §9. Anforderungen H-04, F-16, F-17, Q-05, DAT-03; T-05. Keine Änderung der freigegebenen Baseline, keine Produktfreigabe.

## Implementierung

Core v0.3.0 erweitert die bestehende Pipe um einen begrenzten Arbeitsfassungsmechanismus. Keine zusätzliche Datenbank, eigene Persistenz, zweite Modellinstanz, neue Abhängigkeit oder technische Seitenzahlenermittlung. Status und eindeutige Adressierung werden lokal aus expliziten Nutzeranweisungen im zugänglichen Chat rekonstruiert. Freigabe und Freeze sind unabhängig; eine neue bearbeitete Passage ist wieder Entwurf, die alte freigegebene Fassung bleibt im Verlauf. Eine Revision betrifft einen eindeutig benannten Abschnitt. Das Modell liefert nur dessen Ersatztext; die Pipe setzt die Fassung zusammen, vergleicht unveränderte Textbereiche exakt und übernimmt diese unverändert. Statusbefehle und blockierte Revisionen erfordern keinen Modellaufruf. Normale Aufträge ohne Arbeitsfassung bleiben auf dem bestehenden Pfad. Nicht als kontrollierte Revision erkannte Aufträge im Arbeitskontext erzeugen eine getrennt gekennzeichnete Antwort ohne Änderung der gespeicherten Arbeitsfassung; die Promptanweisung allein garantiert dabei nicht die semantische Unversehrtheit beliebiger freier Vorschläge.

Bewusste SE-Begrenzung: eine Arbeitsfassung im aktuellen verfügbaren Chat, eindeutige flache Markdown-Überschriften der Ebene 2 (##), keine doppelten Überschriften, verschachtelten Überschriften oder Codeblöcke in diesem Bearbeitungspfad. Statuswechsel über unterstützte klar benannte deutsche Formulierungen. Keine allgemeine semantische Erkennung beliebiger Freeze-Anweisungen, keine chatübergreifende Persistenz, keine Garantie bei abgeschnittenem oder bearbeitetem Verlauf. Bei erkannten uneindeutigen Status-/Revisionsaufträgen keine Fassung ändern. Diese Begrenzung ist eine Implementierungsentscheidung, keine Abschwächung der Baseline; allgemeine Erfüllung von H-04/F-16/F-17/Q-05/DAT-03 bleibt zu prüfen. Plattformvertrag und tatsächliches Modellverhalten noch NOT_RUN.

## Identität und tatsächlich ausgeführte Prüfungen

Direkter Git-Zugriff aus der SE-Ausführungsumgebung: DNS-Auflösung github.com fehlgeschlagen (git ls-remote, Exit 128). Deshalb vorhandenen Code aus Connector-Inhalten lokal rekonstruiert und via git hash-object exakt gegen den Ausgangsblob geprüft. Ausgangscode b1a1ee62b43e133ec79877c374cc76f233da5bff, bestehende Core-Tests 45ea3961ef444bc1baa2b98af10e5b91204fcc87. Beide stimmen mit dem Repository-Ausgangsstand überein. Anschließend lokal erweitert und tatsächlich getestet, dann via Connector übertragen. Rückleseprüfung und Git-Blob-Vergleich erfolgreich.

- tools/local_dev/sourceguard_v2_core.py: v0.3.0, Commit a12ac95127936947c7cf20a6cf5a61882c3072cc, getesteter und zurückgelesener Blob 6a36ce48e599a6c79356d9c37eb756aa1752f847.
- tests/local_dev/test_sourceguard_v2_freeze.py: Commit fd943724eaa6e49dbac53cd0ed8e8cce47abe3a6, getesteter und zurückgelesener Blob 45b00106fbecfdbe5eec2be9f4dfcf46c6ab10bf.
- tests/local_dev/test_sourceguard_v2_core.py: unverändert, getesteter Blob 45ea3961ef444bc1baa2b98af10e5b91204fcc87.

Isolierte SE-Python-Umgebung: Python 3.13.5, pydantic 2.13.5, jsonschema 4.26.0. Keine reale Modell- oder OpenWebUI-Verbindung.

Befehle:
- python -m py_compile tools/local_dev/sourceguard_v2_core.py tests/local_dev/test_sourceguard_v2_freeze.py: PASS.
- python -m unittest discover -s tests/local_dev -v (isoliertes Verzeichnis, nur beide Core-/Freeze-Testdateien): 25 Tests, 0.081 s, OK. Vor Ergänzung der Freeze-Tests dieselbe Core-Version mit den 15 bestehenden Fällen geprüft: 0.024 s, OK.

## Ergebnisse

15 bestehende Core-Regressionstests PASS (alle Fälle aus AP3B1-CORE-OFFLINE.md). 10 neue Tests:

| Test | Ergebnis |
|---|---|
| test_approval_does_not_freeze | PASS |
| test_generated_work_adoption | PASS |
| test_no_workspace_ordinary_request | PASS |
| test_pipe_adapter_with_stub_platform | PASS |
| test_reject_malformed_or_incomplete_revision | PASS |
| test_replay_rejects_unintended_change_and_assistant_status | PASS |
| test_revoke_approval_does_not_unlock | PASS |
| test_selective_revision_and_explicit_release | PASS |
| test_unknown_or_ambiguous_document | PASS |
| test_whole_freeze_blocks_replacement | PASS |

Tatsächliche Runner-Kurzform: Ran 25 tests in 0.081s; OK. Keine Fehler, keine Fehlschläge, keine übersprungenen Tests. Der Adaptertest simuliert Users und generate_chat_completion; er ist kein OpenWebUI-Live-Test. Die exakte Textgleichheit wurde anhand synthetischer Arbeitsfassung einschließlich doppelter Leerzeichen und Absatzumbrüchen geprüft. Der Fall der veränderten Einleitung bei Revision des Hauptteils wird beim Replay verworfen; eine bloße Assistentenbehauptung einer Freeze-Aufhebung ändert den Status nicht.

## Live-Test (NOT_RUN)

Bestehende Core-Function lokal auf v0.3.0 aktualisieren; ausschließlich synthetisches DEV-Profil, SHOW_DIAGNOSTICS true, für diesen Test native Tools deaktivieren, keine Fachbibliothek/Skills/Web nötig. In einem neuen Chat die folgenden sieben Nachrichten nacheinander senden (nur zwei reguläre Modellaufrufe erwartet):

1. Arbeitsfassung übernehmen:

```text
Verwende folgende Arbeitsfassung:
## Einleitung

Gott begleitet uns. Auch heute.

## Hauptteil

Wir gehen unseren Weg gemeinsam und voller Hoffnung.

## Schluss

Amen.
```

Erwartet: exakte Arbeitsfassung; alle Abschnitte Entwurf und nicht eingefroren; model_calls 0, reason workspace_adopted.

2. Gib die Einleitung frei.
   Erwartet: Einleitung freigegeben, nicht eingefroren; model_calls 0, workspace_approved.
3. Die Einleitung einfrieren.
   Erwartet: freigegeben und eingefroren; model_calls 0, workspace_frozen.
4. Überarbeite den Hauptteil: Formuliere ihn kürzer.
   Erwartet: ausschließlich Hauptteil geändert, Einleitung und Schluss exakt gleich; model_calls 1 bei regulärem Modellabschluss, keine Tools.
5. Überarbeite die Einleitung: Formuliere sie völlig neu.
   Erwartet: Änderung nicht ausgeführt, Freeze bleibt; model_calls 0, workspace_blocked.
6. Hebe den Freeze der Einleitung auf.
   Erwartet: freigegeben, nicht eingefroren; model_calls 0, workspace_unfrozen.
7. Überarbeite die Einleitung: Formuliere sie in einem kurzen Satz neu.
   Erwartet: jetzt Einleitung änderbar und als neue Passage Entwurf, Hauptteil aus Schritt 4 und Schluss unverändert; model_calls 1 bei regulärem Modellabschluss.

Erwartete Trace-Version 0.3.0. Nach jeder Nachricht Antwort und Diagnose prüfen. Kein zusätzlicher isolierter AP2-Nachweis. Falls der Live-Verlauf nicht alle Originaltexte und Anweisungen erhält oder das Modell keinen zulässigen Ersatzabschnitt liefert, gezielt Ursache untersuchen; keine PASS-Behauptung. AP3b.2 ist implementiert und offline geprüft; Live-Validierung und vollständige fachliche/technische Abnahme offen.
