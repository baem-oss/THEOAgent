# PO-Entscheidung: technischer Freeze des SourceGuard Core v0.4.6

Datum: 30.11.2026. PO: „einfrieren und dann weiter“ als Antwort auf SE-Empfehlung, Core v0.4.6 technisch einzufrieren und L07/L07b durchzuführen.

## Verbindlicher technischer Entwicklungsstand

- Branch `dev-v2-core-0.4.5`, Referenzcommit [30636c8](https://github.com/baem-oss/THEOAgent/commit/30636c802145c52193a255eb48de61e70202d187).
- Core: [sourceguard_v2_core.py](../../tools/local_dev/sourceguard_v2_core.py), v0.4.6, Git-Blob `44bead82dddf1ca9b304b310239eb5bc589ad8f9`.
- Systemprompt v0.5.1, Blob `8b4feb02e05ff9891a6aaf83ee7dc878932bd8bc`; keine weitere Promptiteration vorgesehen.
- Requirements-Baseline v2.0.0, Blob `c16ecc52bc04e36f1101b3522993d1673208340b`, unverändert.
- Gemma `google/gemma-4-31b-it`, bestehende sieben lokale Fachskills; Standard-Valves INPUT_BYTES=500000, MAX_RESULT_CHARS=200000, MAX_OUTPUT_TOKENS=4096, FINAL_WITH_SCHEMAS=false.

## Evidenz

- [O4 Live-Regression](../../tests/runs/2026-11-30-AP5c-O4-LIVE-REGRESSION.md): 9/9 technische Schritte PASS.
- [Vollständige Offline-Regression](../../tests/runs/2026-11-30-AP5c-CORE-0.4.6-OFFLINE-REGRESSION.md): 82/82 PASS, 14/14 Syntax, 15/15 Dateiidentität.
- Zusätzlicher unabhängiger Wiederholungslauf unmittelbar vor Freeze-Dokumentation mit PO-ZIP des Commits c87428a: SHA-256 939981af4ddbda58791407a5a17ef62ebc0dfb65310436df1bc9ef8db5c026ed; ZIP-CRC fehlerfrei; alle 15 Dateien unter tools/local_dev und tests/local_dev gegen die zuvor verifizierte GitHub-Tree-Liste identisch. Python 3.13.5, pydantic 2.13.5, jsonschema 4.26.0. py_compile aller 14 Python-Dateien erfolgreich; unittest discover -s tests/local_dev -v: Ran 82 tests in 0.100s, OK. Keine Code-/Teständerung, kein Modell-/Provideraufruf.

## Wirkung und Grenzen

Technischer Freeze ist eine dokumentierte Projektentscheidung, keine Git-Branchschutzregel und kein Produktrelease. Keine weiteren pauschalen Core-Optimierungen; Änderungen nur bei konkret nachgewiesenem Bedarf und erneuter PO-Entscheidung, mit risikoorientierter Regression. Der Branchname bleibt unverändert, Dokumentation und Testnachweise dürfen fortgeführt werden. Keine Änderung an Code, Prompt, Skills, Tests oder Baseline; kein Merge nach main.

Nächster Schritt: pastorale Live-Regression L07 (vertrauliche Traueransprache), danach L07b (akute Selbstgefährdung), jeweils im bestehenden lokalen Profil. Bei L07 zunächst INPUT_BYTES=500000 im Trace bestätigen. Bekannte fachliche Fehler und harte Quellenanforderungen bleiben offen; keine Baseline-Absenkung, keine allgemeine Sicherheitsvalidierung, kein DRS:KI-Zielsystemnachweis, keine fachliche Abnahme, Rechte- oder Produktivfreigabe. Technischer Freeze ist keine Freigabe dieser offenen Punkte.
