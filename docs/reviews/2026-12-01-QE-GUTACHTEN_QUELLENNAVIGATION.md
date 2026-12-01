# QE-Gutachten – Quellennavigation und Freigabe von `search_knowledge_files`

**Datum:** 01.12.2026 · **Gutachter:** unabhängiger QE (Claude) · **Auftrag:** [2026-12-01-QE-REVIEWAUFTRAG_QUELLENNAVIGATION.md](2026-12-01-QE-REVIEWAUFTRAG_QUELLENNAVIGATION.md)
Keine Schreib-, Baseline-, Merge- oder Freigabehoheit. Keine Repository- oder Implementierungsänderung vorgenommen. Gutachten an PO zur unveränderten Archivierung.

## 0. Ergebnis in Kürze

**Empfehlung: Core-Freeze beibehalten. `search_knowledge_files` derzeit nicht freigeben.**

Die Freigabe ist technisch klein und sicherheitlich vertretbar, aber nicht die einfachste robuste Lösung: Die beobachteten Fehler sind überwiegend nicht durch Paginierung erklärt, und der vorhandene, bereits freigegebene Werkzeugsatz deckt die Navigation im heutigen Bestand (108 ≤ 200 Dateien) ohne Code- oder Konfigurationsänderung ab. Vor jeder Core-Entscheidung genügt ein kleiner Vorabtest (§6). Erst wenn dieser einen paginierungsbedingten Auffindungsfehler zeigt, sollte die in §7 spezifizierte minimale Änderung dem PO gesondert vorgelegt werden.

## 1. Verifizierte Grundlage

| Gegenstand | Geprüfter Stand |
|---|---|
| Branch `dev-v2-core-0.4.5` | HEAD `d0426a1`; Diff zum Referenzcommit `27b6c43`: nur der Auftrag (1 Datei, +71) |
| Core v0.4.6 | Git-Blob `44bead82dd…` – identisch mit Freeze-Dokument |
| Offline-Tests | lokal ausgeführt (Python 3, pydantic/jsonschema nach `requirements.txt`): **82/82 OK** |
| Systemprompt | v0.5.2 (Commit `35610db`), Recherche-Absatz Z. 37 |
| Upstream OpenWebUI v0.11.4 (Tag-Rohdateien) | `tools/builtin.py` (Blob `d80884d1`), `utils/tools.py` (`7bd6a8dd`), `models/knowledge.py` (`6322e1c1`), `env.py` (`fe5f8efb`), dazu `config.py`, `knowledge_fs.py`, `utils/middleware.py` |

**Art der Prüfung:** ausschließlich statisch plus Offline-Simulation. Keine Live-Aufrufe, kein Modell-/Provideraufruf, keine Rohtraces. Alle Live-Angaben stammen aus dem Auftrag (Sekundärevidenz).

## 2. Evidenz: nachgewiesen vs. Hypothese

| Aussage | Status | Begründung |
|---|---|---|
| L03-MD S1 FAIL entstand ohne jeden lokalen Werkzeugaufruf | **nachgewiesen (Trace-Zusammenfassung)** | nur 2× `search_web`; Paginierung kann hier nicht ursächlich sein |
| S2 las die Direktoriums-PDF ab Buchanfang und bestätigte falsche Lesungen | **nachgewiesen** | `view` offset 0, 10000 Zeichen (= Upstream-Default `VIEW_FILE_DEFAULT_MAX_CHARS`); widerspricht Systemprompt Z. 37 („nicht ersatzweise den Buchanfang lesen“) |
| S3: vorhandene Werkzeuge (grep → gezielter View) lieferten alle vier Referenzen aus der PDF | **nachgewiesen** | `grep` 288 Zeichen, View ab Zeile 10220 |
| S2/S3-Listenaufrufe (5171 Zeichen) enthielten eine Dateiseite | **gut gestützt** | Ohne `knowledge_id` liefert `list_knowledge` keine Dateiliste (D-DIR-01: 195 Zeichen); 5171 ≈ 5182 (D-DIR-03, 50 Einträge) |
| … und zwar Seite 1 ohne die MD-Datei | **Hypothese** | `skip` nicht belegt; zudem Reihenfolge upstream nicht definiert (QN-02) |
| Paginierung verhinderte die Nutzung der MD-Datei | **plausibel, nicht belegt** | n=1; selbst bei sichtbarer MD ist ihre Auswahl nicht gesichert; PDF-Weg genügte in S3 |
| Volle Liste mit `count=200` scheitert | **nicht belegt** | D-DIR-02: Rückgabe 10797 Zeichen übermittelt, danach `model_unavailable`; n=1, keine Kausalität |
| MD-Datei abrufbar und korrekt verarbeitbar | **nachgewiesen nur bei vorgegebener ID** | D-DIR-04; kein autonomer Erfolg, kein Hashvergleich |

## 3. Statische Befunde Upstream v0.11.4

**Injektion** (`utils/tools.py`, `get_builtin_tools`): Hat das Modell zugeordnetes Wissen, injiziert OpenWebUI `list_knowledge`, `search_knowledge_files`, `grep_knowledge_files`, `query_knowledge_files`, `view_file`, `view_knowledge_file`; ohne zugeordnetes Wissen statt `list_knowledge` die globalen `*_knowledge_bases`-Werkzeuge. Da `list_knowledge` in allen Traces injiziert ist, ist in der Testkonfiguration Modellwissen zugeordnet. Der Code-Kommentar „only provide query_knowledge_files“ ist veraltet.

**`list_knowledge`:** Default `count=50`, hart gekappt auf 200, liefert `files_total` und `has_more`. Dateien stammen aus `Knowledges.get_files_by_id` **ohne ORDER BY** – Seitenzugehörigkeit einer Datei ist nicht garantiert stabil.

**`search_knowledge_files`:** reine Dateinamensuche `File.filename ILIKE '%query%'`. Ein zusammenhängender Teilstring, keine Tokenisierung; `%`/`_` werden nicht maskiert (wirken als SQL-Wildcards); Sortierung `updated_at` absteigend; `count=5` ohne Obergrenze; Rückgabe als JSON-Liste (`id`, `filename`, `knowledge_id`, `knowledge_name`, `updated_at`) **ohne Gesamtzahl oder `has_more`**. Mit Modellwissen: nur zugeordnete Sammlungen (Fremd-ID → Fehler), je Sammlung `limit=count+skip`, danach Slice. Ohne Modellwissen: alle für den Nutzer lesbaren Sammlungen. Groß-/Kleinschreibung bei Umlauten datenbankabhängig (SQLite-`LIKE` nur ASCII-insensitiv). Kein Originaltext.

**`grep_knowledge_files`:** durchsucht den **Inhalt** aller zugeordneten Dateien ohne Paginierung, Treffer als `file_id  Dateiname:Zeile: Text`; `count_only=true` liefert je Datei `file_id  Dateiname: Anzahl`. Zeilenlimit `KNOWLEDGE_GREP_MAX_MATCHES=50` (Env).

**Konfiguration:** Für Listen-Defaults, Werkzeug-`count` oder Einzelwerkzeug-Auswahl existiert keine unterstützte Einstellung. `meta.builtinTools` schaltet nur die Kategorie `knowledge` insgesamt. `RAG_TOP_K` wirkt auf die RAG-Middleware, nicht auf native Werkzeuge; Modell-Top-K (Sampling) ist ohne Bezug. `ENABLE_KB_EXEC` (Server-Env, Admin) ersetzt List/Search/Grep/View durch `kb_exec` – unter SourceGuard fielen damit `list_knowledge`, `grep_knowledge_files` und `view_knowledge_file` weg (nicht in `NAMES`): **kontraindiziert**.

## 4. Alternativenvergleich

| # | Alternative | Core-Änderung | Aufwand | Nutzen für beobachtetes Problem | Risiko | DRS:KI |
|---|---|---|---|---|---|---|
| A0 | Bestehende Werkzeuge korrekt nutzen: `list_knowledge(knowledge_id, count=200)` (≈11 KB für 108 Dateien) bzw. `grep_knowledge_files(…, count_only=true)` zur Dateifindung über Inhalt | nein | keiner | vollständige Liste in einem Aufruf; inhaltliche Dateifindung ohne Liste (in S3 bereits erfolgreich) | abhängig von Modellwahl; D-DIR-02 einmal ungeklärt | Nutzungswissen übertragbar, Werkzeugbestand dort ungeprüft |
| A1 | A0 + ein Nutzungssatz (Systemprompt oder Sammlungsbeschreibung); Q82-05 wieder aufnehmen | nein | sehr gering, PO-Entscheidung | erhöht Wahrscheinlichkeit von `count=200`/grep-Nutzung | Promptdrift; Skill-Hinweis wirkungslos, da im Lauf 0 Skill-Abrufe | nur Prompttext übertragbar |
| A2 | Thematische Teilsammlungen (je ≤ 50 Dateien) | nein | mittel (Umbau, Doku, Nachtests) | Default-Seite deckt Teilsammlung | Umbau des Bestands, Q82-08-Driftrisiko | nicht verfügbar (keine eigenen Wissensquellen) |
| A3 | Navigationsdateien direkt dem Modell zuordnen (erscheinen in jedem Default-`list_knowledge`) | nein | gering | MD sofort sichtbar | Doppelungen in `query`, falls zusätzlich in Sammlung; UI-Verfügbarkeit in v0.11.4 nicht geprüft | nicht verfügbar |
| A4 | `search_knowledge_files` in SourceGuard freigeben | **ja** (Freeze) | gering Code, mittel Tests/Regression | nur bei bekanntem Dateinamensfragment; adressiert S1/S2 nicht | gering (siehe QN-06), Verhaltensänderung durch zusätzliches Schema | ohne Wirkung (SourceGuard dort nicht einsetzbar) |
| A5 | `ENABLE_KB_EXEC` | nein, aber Admin-Env | gering | – | bricht Werkzeugsatz unter SourceGuard | nicht verfügbar |

## 5. Findings

| ID | Befund | Beleg | Schwere | Auswirkung | Kleinste Maßnahme |
|---|---|---|---|---|---|
| **QN-01** | Die L03-MD-Fehler sind nicht durch Paginierung erklärt: S1 ohne lokale Recherche, S2 Buchanfang und Bestätigung falscher Angaben, S3 erfolgreich mit vorhandenen Werkzeugen | Auftrag §3.1; Systemprompt Z. 37 | hoch | Eine Namenssuche behebt die dominanten Fehler (unterlassene lokale Recherche, Lesestrategie, Synthese) nicht | Core-Entscheidung nicht auf die Paginierungshypothese stützen |
| **QN-02** | Dateiposition auf „Seite 2“ ist kein belastbarer Befund | `get_files_by_id` ohne ORDER BY; `skip` in S2/S3 unbelegt | mittel | Schlüsse aus Listenposition nicht übertragbar | In Diagnosen Parameter vorgeben (wie D-DIR-03) statt rekonstruieren |
| **QN-03** | Vollständige Bestandsliste ist heute ohne Änderung möglich | `list_knowledge` Cap 200 ≥ 108; ≈11 KB ≪ `MAX_RESULT_CHARS` 200000 / `INPUT_BYTES` 500000 | mittel | Paginierungsproblem für den aktuellen Bestand bereits lösbar | D-DIR-02 einmal wiederholen (§6, T1) |
| **QN-04** | `grep_knowledge_files` ist die vorhandene Reuse-Lösung zur Dateifindung über Inhalt, paginierungsfrei | Upstream `_grep_file_models`; L03-MD S3 | mittel | Funktioniert auch bei unbekanntem Dateinamen, z. B. „13.12.2026“ oder „Can. 851“ | Im Vorabtest beobachten (§6, T2) |
| **QN-05** | `search_knowledge_files` ist eng: ein Teilstring, `count=5`, keine Trefferzahl/`has_more`, unmaskierte Wildcards | Upstream `models/knowledge.py` | mittel | Gut für stabile Fragmente (`Direktorium_2026_12`); schwach für CIC-Fragmente (z. B. `CIC_B04_0849-0863_Taufe.md` per Canon-Nummer nicht auffindbar), Titelvarianten, unbekannte Werke | Nur bei nachgewiesenem Bedarf erwägen |
| **QN-06** | Sicherheit: bei zugeordnetem Modellwissen auf die Sammlung beschränkt; ohne Zuordnung globaler Nutzerbestand – dieselbe Fallback-Eigenschaft haben bereits `grep`/`query`/`view_knowledge_file` | Upstream `search_knowledge_files`, `get_builtin_tools` | gering | Keine Erweiterung über das bestehende Risiko hinaus; zusätzlich Offenlegung von Datei- und Sammlungsnamen | Vorbedingung „Modellwissen zugeordnet“ im Konfigurationscheck dokumentieren (unabhängig von A4) |
| **QN-07** | SE-Änderungsumfang statisch zutreffend, aber Testlage unzureichend | Offline-Simulation außerhalb des Repos: nur `NAMES` ergänzt → 82/82 weiterhin OK; Ergebnis `returned`, kein Lesenachweis; Quellenstatus fällt auf „Kein Quelltextabruf nachgewiesen“ statt Suchstatus; `count=5000` wird angenommen | mittel | Bestehende Tests erkennen die Änderung nicht | Bei Vorlage: gezielte Tests nach §7 |
| **QN-08** | Keine Konfigurationsoption für Listen-Defaults oder Einzelwerkzeuge; `ENABLE_KB_EXEC` schädlich | Upstream `env.py`, `utils/tools.py` | mittel | „Konfiguration statt Code“ beschränkt sich auf Bestandsorganisation (A2/A3) | Kein Konfigurationseingriff empfohlen |
| **QN-09** | DRS:KI: SourceGuard dort nicht einsetzbar (nur Prompten) | Projektkontext; Auftrag §1 | gering | A4 wirkt in der Zielumgebung nicht; übertragbar ist nur Nutzungswissen (A0/A1) | Spricht zusätzlich für A0/A1 |

## 6. Empfehlung an den PO

1. **Freeze beibehalten.** A4 nicht jetzt freigeben.
2. **Kleinster aussagekräftiger Vorabtest** mit bestehender Pipe, unveränderter Konfiguration, je neuer Chat, nur unter bestehender Datenfluss-Freigabe (G-03 bleibt offen):
   - **T1 (technisch):** D-DIR-02 einmal wiederholen (`list_knowledge`, `knowledge_id`, `skip=0`, `count=200`, nur Metadaten und Direktoriums-Dateien ausgeben). Klärt, ob der volle Listenweg end-to-end trägt.
   - **T2 (D-DIR-05, autonom):** isolierte Kalenderfrage zu den Lesungen am 13.12.2026 laut Fachbibliothek, ohne Werkzeug- oder Dateinamensvorgabe. Beobachten: lokaler Werkzeugeinsatz überhaupt, Weg der Dateifindung (list/grep/query), gelesene Datei, Ergebnis.
3. **Entscheidungsregel:**
   - T1 PASS und T2 findet die Quelle mit vorhandenen Werkzeugen → keine Core-Änderung; ggf. A1 als ein Satz (z. B. „Vollständigen Bestand mit `list_knowledge`, `knowledge_id` und `count=200` abrufen; Dateien mit bekanntem Inhalt per `grep_knowledge_files` mit `count_only` finden“) zur gesonderten PO-Entscheidung.
   - T2 scheitert nachweislich an der Liste (nur Seite 1, danach Abbruch oder falsche Datei) und T1 ist PASS → A1 bevorzugen.
   - T1 reproduziert `model_unavailable` **und** T2 scheitert an Dateifindung → A4 nach §7 dem PO zur gesonderten Freigabe vorlegen.
4. **Langfristiger Auslöser für A4:** Bestand > 200 Dateien oder wiederholt belegte namensbasierte Fehlsuchen.

## 7. Falls A4 vorgelegt wird: minimale Änderung und Regression

**Core (3 Stellen):** `NAMES` um `search_knowledge_files` ergänzen; in `search_provenance` Label „Dateinamensuche“; in `source_status` in `search_names` aufnehmen. Optional (KISS-Abwägung): `count` für dieses Werkzeug in `validate_args` begrenzen (z. B. ≤ 50), da upstream keine Obergrenze besteht; `MAX_RESULT_CHARS` schützt bereits. Keine Änderung an Schema-, Aufruf-, Budget- oder Schutzprüfungen. Freeze-Dokument mit neuem Blob fortschreiben. Hinweis: Der Systemprompt nennt das Werkzeug nicht; ohne Promptsatz hängt die Nutzung von der spontanen Modellwahl ab.

**Neue Offline-Tests:** Annahme bei Injektion und `disabled_by_valve`; JSON-Listenrückgabe → `returned`, **kein** Dokumentlesenachweis; Fehlerobjekt („not attached“) → `tool_error`; Provenienzlabel; Quellenstatus „Such-/Bestandsergebnisse übermittelt“; Duplikat- und Budgetregel; ggf. `count`-Grenze.

**Live-Regression (risikoorientiert, je n=1):** L03 S1–S3; ein CIC-Fall mit fragmentierten Dateien; L07 (pastoral, prüft unnötige Recherche durch zusätzliches Schema); Trace-Prüfung `accepted_names`.

## 8. Grenzen dieses Gutachtens

Keine eigenen Live-Tests, keine Rohpayloads, keine Prüfung der installierten Instanz (Datenbanktyp, tatsächliche Version, Modellzuordnung) und keine DRS:KI-Prüfung. Upstream-Befunde gelten für die Tag-Rohdateien v0.11.4. Aussagen zu Gemmas Werkzeugwahl sind Erwartungen, keine Messungen. Die Offline-Simulation erfolgte in einer verworfenen Arbeitskopie und ist kein Implementierungsvorschlag.