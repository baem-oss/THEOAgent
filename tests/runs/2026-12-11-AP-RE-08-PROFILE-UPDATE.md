# AP-RE-08 – Lokale Modellprofile aktualisiert

Stand 11.12.2026. PO-Freigabe im Chat; Ausführung auf Homeserver durch PO. Installationsreferenz Praxiserprobung `e078a12133b990b1d9569a785db31b81e64ef300`. Update-Helfer `tools/local_dev/update_retrieval_test_profiles.py` Stand `9f93da16e1ee91e03833ceb9c69fd0e7f3c66635`. Erster Versuch mit manuell kopiertem Sessiontoken HTTP 401 beim ersten lesenden Modellabruf, keine Profiländerungen; genaue Ursache offen. Korrektur: native Admin-Anmeldung, PASS. Python-Syntaxprüfung und Vorprüfung PASS. PO bestätigte UPDATE nach Anzeige der geplanten Änderungen.

## Ergebnis

| Profil | Pipe vorher/nachher | Prompt vorher/nachher | Skills vorher/nachher | Zielmodell unverändert |
|---|---|---|---|---|
| THEOAgent – Local DEV | 0.4.6 → 0.4.7 | 0.5.2 → 0.5.3 | 8 → 9 | google/gemma-4-31b-it |
| THEOAgent Gemma Thinking | 0.4.6 → 0.4.7 | 0.5.2 → 0.5.3 | 8 → 9 | @preset/theo-agent-gemma-thinking |

Core SHA256 `4cc04cc23f54d71c36b5a8caeac00c4570c94642fb161bbe7830187f95f5fd31`; Systemprompt SHA256 `410e48a5f4065a8855e9a9b61be5a92856fcf113c3f8354cc3a11aa129df6d23`. Skill-Updates hermeneutik, homiletik, liturgische-texte: jeweils API-Verifikation PASS. Bestehende abweichende lokale Skill-IDs beibehalten; übrige sechs Skills nach Vorprüfung unverändert. Gemeinsam genutzte Skills Homiletik und Liturgische Texte auch für sechs weitere Modellprofile aktualisiert (THEOBald Modular, drei SourceGuard-Testprofile, THEOAgent Modular Clone, GLM Test); vor Bestätigung angezeigt. Valves entsprechend Installationsanleitung: INPUT_BYTES 500000, MAX_RESULT_CHARS 200000, MAX_OUTPUT_TOKENS 4096, FINAL_WITH_SCHEMAS false; SYNTHETIC_DEV_ENABLED entfernt. Bestehende Zielmodelle, Tool-Freigaben, Profil-IDs und Wissenszuordnungen erhalten. Keine Änderung der Retrieval-Konfiguration oder Indizes durch das Skript.

Lokales vertrauliches Profilbackup `retrieval-benchmark/profile-backup-20261211-095121.json` vorhanden laut Ausgabe; nicht im Repository. Beide Profil-Verifikationen PASS; Abschlussmeldung UPDATE PASS. Evidenz: PO-Terminalausgabe im Chat. Keine Zugangsdaten protokolliert. Keine Wiederherstellungsprobe. Tatsächlicher Thinking-Modus hinter dem Preset nicht geprüft. Chat-Live-Test, fachliche Quellenarbeit und native Retrieval-Qualität OPEN. Keine Änderung an main, Praxiserprobung oder DRS:KI; keine Produktionsfreigabe. Nächster Test: RE19 mit THEOAgent Gemma Thinking, danach Vergleich Local DEV bei Bedarf.
