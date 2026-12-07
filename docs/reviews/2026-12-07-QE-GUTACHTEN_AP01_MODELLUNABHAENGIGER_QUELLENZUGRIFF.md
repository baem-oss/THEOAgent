# QE-Gutachten AP01 – Modellunabhängiger Quellenzugriff

**Datum:** 07.12.2026 · **Gutachter:** unabhängiger QE (Claude) · **Auftrag:** QE-Prüfauftrag AP01 vom 07.12.2026 (PO/SE)
Keine Entscheidungs-, Freigabe-, Baseline-, Merge- oder Repository-Hoheit. Keine Repository-Schreiboperation, keine Implementierung, keine Live-, Modell- oder Provideraufrufe. Gutachten an PO zur unveränderten Archivierung.

## 0. Ergebnis in Kürze

| Frage | Antwort |
|---|---|
| **Technisch machbar?** | **Ja, lokal ohne Einschränkung.** Die injizierten Callables sind in OpenWebUI 0.11.4 bereits an Request, Benutzer und Modellwissen gebunden. Der Core ruft sie schon heute selbst auf (`run_core`, Z. 594). Das Sprachmodell wählt nur Name und Argumente. Programmgesteuert heißt: Diese Wahl trifft der Pipe-Code. |
| **Berechtigungskonform?** | **Nur mit eigener Scope-Prüfung.** `view_knowledge_file` und `grep_knowledge_files` mit `file_id` prüfen nur die Leserechte des Benutzers, nicht die Zuordnung zum Modell. Für Admins entfällt die Rechteprüfung ganz (AP01-04). |
| **Nachvollziehbar?** | **Mit kleinen Anpassungen.** Die Provenienzfunktionen sind wiederverwendbar. Es fehlen ein Herkunftsmerkmal „von der Pipe veranlasst“ und die Zeilenbereiche aus der Upstream-Rückgabe (AP01-07). |
| **DRS:KI?** | **Abhängig vom Betreiber.** Ohne Administratorrechte für eine Function ist kein programmgesteuerter Zugriff möglich. Der Werkzeugbestand hängt von der Betreiberkonfiguration ab (AP01-09). |
| **Löst es das Hauptproblem?** | **Nur teilweise.** Die Erstprompts R01–R04 enthalten **keine** eindeutigen Referenzen. Eine deterministische Auflösung greift dort nicht, nur beim Kalenderfall (AP01-02). Hinzu kommt, dass Gemma auch bei geliefertem Originaltext fehlerhaft auswertet (AB-11). |
| **Baseline-konform?** | Der **isolierte Machbarkeitstest** ist konform. Eine **Vorabrecherche oder Aufgabeneinordnung im Produktpfad** liegt außerhalb des geschlossenen Interventionsrahmens von RANF-07 (AP01-03). Konform ist nach QE-Lesart eine **nachgelagerte deterministische Nachlese** genannter, aber ungelesener Normen. Diese Lesart muss der PO bestätigen. |
| **SE-Hypothese 0,5–1,5 PT** | **Mit Einschränkung bestätigt.** Für einen lokalen Machbarkeitsnachweis der Ebenen 1–2 sind realistisch **1,25–1,5 PT SE plus ca. 0,5 PT PO** anzusetzen. Die untere Grenze von 0,5 PT halte ich nicht für erreichbar. Core-Integration, DRS:KI und Ebene 3 sind darin nicht enthalten. |

**Empfehlung:** AP01 auf einen lokalen Machbarkeitsnachweis mit einer separaten Probe-Pipe begrenzen, ohne Sprachmodell, ohne Core-Änderung und mit Ausgabe nur von Metadaten (§8). Vorher die Offline-Regression für Core v0.4.7 im Repository reparieren (AP01-13). Parallel entscheidet der PO, welche Interventionsklasse überhaupt verfolgt werden soll (§5). Der Test zeigt nur, was technisch geht, nicht, was zulässig ist.

## 1. Verifizierter Stand

| Gegenstand | Geprüft |
|---|---|
| `Praxiserprobung` | HEAD `e078a12` (04.12.2026), bestätigt |
| `gemma-reasoning` | HEAD `733740a` (02.12.2026), bestätigt; alle acht im Auftrag genannten Dokumente vorhanden und gelesen |
| Core v0.4.7 | Blob `ef5de029` in `Praxiserprobung/Installation/` und `dev-v2-core-0.4.5/tools/local_dev/` (HEAD `f0cd035`) identisch. Diff zu v0.4.6 (`d95cdbf1`): nur Versionsstrings und Entfernung von `SYNTHETIC_DEV_ENABLED` |
| Offline-Tests | Lokal ausgeführt auf `dev-v2-core-0.4.5`: **82 Tests, 4 Errors** (AP01-13). In einer verworfenen Arbeitskopie nach Anpassung reiner Testartefakte: **82/82 OK** |
| OpenWebUI | Tag `v0.11.4`, Commit `8bd8b4f`. Blobs: `tools/builtin.py` `d80884d1`, `utils/tools.py` `7bd6a8dd` (identisch mit den Vorgutachten), `tools/knowledge_fs.py` `355ae3cc`, `utils/middleware.py` `82346043`, `functions.py` `41e1a42d`, `retrieval/utils.py` `055f7501` |
| Requirements | Baseline v2.1.0 (RANF-07, Interventionskatalog, F-03 bis F-07, N0–N4), Zielarchitektur AP2.4 |

**Art der Prüfung:** statische Code- und Dokumentenanalyse plus lokale Offline-Tests. Alle Live-Angaben sind Sekundärevidenz aus PO-Traces und SE-Berichten. Keine Prüfung der installierten Instanzen (lokal, DRS:KI DEV oder PROD).

## 2. Bereits untersucht vs. offen (4.1)

| Kategorie | Bestand | Bedeutung für AP01 |
|---|---|---|
| **Nachgewiesene technische Funktionalität** (Live, PO-Traces) | Native Werkzeugschleife (AP2.1). Injektion: 37 injiziert, 7 akzeptiert (AP2.2a). Vollständige Liste `count=200` mit 108/108 Dateien (T1, 01.12.). Gezielter View mit vorgegebener ID korrekt (D-DIR-04, D-CIC-04). Kette grep → View erfolgreich (L03-MD S3). | Die Werkzeuge liefern im lokalen Profil Text. **Nicht wiederholen.** |
| **Modellgesteuerte Werkzeugtests** | AP7 (39 Läufe), AP8.2 (CIC R01–R04, Kalender T2/T2-B/T2-C, D-DIR-01…04, D-CIC-03…05), Gemma ON R01–R04, AP4 mit gpt-oss | Hinreichend für die Befunde „Aktivierung fehlt“ (S1: 0/4 lokale Abrufe) und „Auswertung fehlerhaft trotz Text“ (AB-11). **Keine weiteren modellgesteuerten Läufe nötig.** |
| **Statische Codeanalyse** | Vorgutachten QN (Injektion, Listen-, Such- und grep-Semantik), AB (51-Zeichen-Fehler = Regex-Zeitbudget, durch Serverlogs vom 30.11. gestützt). Dieses Gutachten: Scope von View und grep, Überschreibbarkeit der Bindung, Umgehung der Werkzeugfreigabe, Hybridsuche, 38-Zeichen-Fehler, API-Zugang | Ausreichend für die Machbarkeitsbewertung |
| **Modellunabhängige Werkzeugtests** | **Keine.** `native_tool_inventory_v2.py` und `drs_ki_tool_contract_probe.py` listen nur Schemas auf, ohne Aufruf. Die 82 Offline-Tests nutzen Stubs statt Upstream. Die CIC-Generatortests prüfen Daten, keine Werkzeuge. | **Einzige echte Evidenzlücke.** Gegenstand des Testplans §8 |
| **Unbestätigte Hypothesen** | (H1) Semantische Suche mit dem unveränderten Nutzerprompt findet die einschlägigen Dateien. (H2) Die deterministische Canon- und Datumsauflösung ist über alle Dateien zuverlässig. (H3) Werkzeugbestand, Version und Embedding-Konfiguration in DRS:KI. (H4) Vorab bereitgestellter Text verbessert Gemmas Antwort. H4 ist durch AB-11 bereits teilweise widerlegt. | H1 und H2 mit Ebenen 1–2 prüfbar, H3 nur über Betreiberauskunft, H4 optional (Ebene 3) |

## 3. Technische Machbarkeit (4.2)

### 3.1 Zugriff auf die Callables

- **Bereitstellung:** `functions.py` Z. 282 übergibt `metadata['tools']` als `__tools__`. Für jede Builtin-Funktion bindet `utils/tools.py` Z. 771–786 die Parameter `__request__`, `__user__`, `__model_knowledge__`, `__metadata__` und weitere per `functools.partial` (Z. 219). Der Pipe-Code ruft `tools[name]['callable'](**args)` direkt auf, genau wie der Core.
- **Voraussetzungen für die Injektion:**
  - `use_builtin_tools` ist erfüllt (`middleware.py` Z. 2809–2813): `session_id` vorhanden, `function_calling` nicht `legacy`, Modellfähigkeit `builtin_tools`.
  - Die Kategorie `knowledge` ist aktiv.
  - Dem Modell ist Wissen zugeordnet.
  - `ENABLE_KB_EXEC` ist **nicht** gesetzt (`utils/tools.py` Z. 604–643).
  - Ohne zugeordnetes Modellwissen injiziert OpenWebUI statt `list_knowledge` die globalen Werkzeuge `*_knowledge_bases`. Deren Scope umfasst alle für den Benutzer lesbaren Sammlungen.
- **Automatisierbarkeit:** `session_id` stammt aus dem Request-Body (`main.py` Z. 1274). Eine Probe lässt sich daher auch per API mit dem Token eines Nicht-Admin-Benutzers ansteuern. Das ist statisch abgeleitet und nicht live geprüft.

### 3.2 Werkzeuge im Einzelnen (Upstream v0.11.4)

| Werkzeug | Scope und Berechtigung | Parameter und Grenzen | Rückgabe | Fehler, Zeit |
|---|---|---|---|---|
| `list_knowledge` (Z. 3009) | Nur `__model_knowledge__`; Sammlung mit Leserecht; Admin ohne Prüfung | `count` ≤ 200, Standard 50; Reihenfolge ohne ORDER BY (QN-02) | JSON: Sammlungen; Dateien (`id`, `filename`) nur mit `knowledge_id` | JSON `error` |
| `query_knowledge_files` (Z. 3151) | Mit Modellwissen nur dessen Sammlungen; **`knowledge_ids` wird dann ignoriert** (Z. 3269) | `count` frei; Vektor- oder **Hybrid- und Reranker-Suche gemäß Admin-RAG-Konfiguration** (`retrieval/utils.py` Z. 699–729) | JSON-Liste: `content`, `source`, `file_id`, `distance`; **keine Zeilen- oder Seitenangabe**, solange `RAG_SOURCE_METADATA_KEYS` leer ist | Embedding-Funktion erforderlich, eventuell extern |
| `grep_knowledge_files` (Z. 2629) | Ohne `file_id`: Modellwissen. **Mit `file_id`: nur Benutzerrecht** (`_has_read_access_to_file`, Z. 105) | Höchstens 50 Treffer (`KNOWLEDGE_GREP_MAX_MATCHES`); **Muster mit `\|`, `.*`, `\s`, `[…]` u. a. werden automatisch als RE2-Regex behandelt** | **Klartext** `file_id  Dateiname:Zeile: Text` oder `No matches …` | Regex-Zeitbudget **2,0 s** nur bei Regex-Mustern (`knowledge_fs.py` Z. 35, 90–125) |
| `view_knowledge_file` (Z. 2863) | **Nur Benutzerrecht** über irgendeine Sammlung mit der Datei, Dateibesitz oder Adminrolle; **keine Prüfung der Modellzuordnung** | Zeichenmodus: Standard 10 000, Obergrenze 100 000. Zeilenmodus: ohne `end_line` 100 Zeilen | JSON: `id`, `filename`, `content` (im Zeilenmodus mit `N: `-Präfix), `total_lines`, `showing_lines`, `knowledge_id`/`knowledge_name`, `next_*` | JSON `error` (`File not found`, `Access denied`) |

**Zuordnung beobachteter Fehlersignaturen:**

| Signatur | Bedeutung | Status |
|---|---|---|
| **51 Zeichen** (`{"error": "Search exceeded 2s, narrow the pattern"}`) | Regex-Zeitbudget überschritten | Bereits AB-08 |
| **38 Zeichen** (`{"error": "No accessible files found"}`) | `file_id` existiert nicht, etwa weil ein Dateiname statt einer ID übergeben wurde. Eine vorhandene, aber nicht lesbare Datei ergäbe stattdessen 27 Zeichen (`File not found`). | Löst CIC-F05, zweite Signatur, statisch |

**Timeouts:** Weder die Werkzeuge noch der Core setzen eigene Zeitgrenzen. Datenbank- und Embedding-Latenzen sind unbegrenzt.

### 3.3 Umgebungen

| | Lokal (PO-Instanz) | DRS:KI DEV | DRS:KI PROD |
|---|---|---|---|
| Probe-Function installieren | PO als Admin: ja | Nur durch die technisch Verantwortlichen mit Adminrechten | Keine Probes in PROD |
| Werkzeugbestand | Bekannt: 7 akzeptiert | **Ungeprüft.** Am 18.11. war `list_knowledge` nicht verfügbar, `list_knowledge_bases` und `search_knowledge_files` schon (WISSENSKORPUS_BESTAND). Das entspricht dem Zweig ohne Modellwissen. | Unbekannt |
| Version, `ENABLE_KB_EXEC`, Embedding, `tool_approval_mode` | Prüfbar | Nur per Betreiberauskunft | Nur per Betreiberauskunft |
| Ohne Adminrechte | – | **Kein programmgesteuerter Zugriff möglich.** Werkzeuge nur modellgesteuert; Workspace-Tools würden wieder vom Modell ausgelöst | – |

### 3.4 Isolierter Test außerhalb des eingefrorenen Core

Machbar über eine **separate Probe-Pipe** nach dem Vorbild der AP2-Probes:

- eigene Function und eigenes Modellprofil mit derselben Wissenszuordnung wie THEOAgent;
- **kein `generate_chat_completion`**, also kein Sprachmodell;
- fester interner Testplan;
- Ausgabe nur von Metadaten und SHA-256-Werten.

Core, Systemprompt und Praxiserprobung bleiben unberührt. Die Offline-Stub-Tests sollten die Upstream-Rückgabeformate einschließlich der Fehlersignaturen nachbilden.

## 4. Wiederverwendung des Core (4.3)

| Funktion | Wiederverwendbar? | Bewertung |
|---|---|---|
| `prepare_tools()` | **Ja, unverändert** | Prüft Vorhandensein, Callable und Schema vor jedem programmgesteuerten Aufruf. Mit `tool_diagnostics()` lassen sich die Voraussetzungen aus §3.1 diagnostizieren. |
| `validate_args()` | **Ja, unverändert und zwingend** | Erlaubt nur Schemaeigenschaften. Verhindert so das Überschreiben gebundener Parameter wie `__model_knowledge__=None` oder `__user__` (AP01-05). Setzt Zahlengrenzen (`max_chars` ≤ 60 000, Zeilenspanne < 2000). |
| `read_metadata()` | **Ja, mit Lücke** | Erfasst Dokumentidentität und Textumfang. Übernimmt aber weder `showing_lines` noch `id` aus der Upstream-Rückgabe; Zeilenbereiche erscheinen daher in keiner Provenienz (AP01-07). `text_chars` enthält im Zeilenmodus die `N: `-Präfixe. |
| `run_core()` | **Nein** | Die Werkzeugausführung (Aufruf, Decode, Maskierung, Übergröße, Duplikat, Status; Z. 565–633) steht inline in der Modellschleife. Kleinste Lösung für eine spätere Integration: Auslagerung in `execute_tool()`, die Modellpfad und Pipe-Pfad gemeinsam nutzen. Das ist eine Core-Änderung. Für die Probe genügt eine Kopie. |
| `provenance_summary()`, `source_status()` | **Ja, wenn die Ereignisse dem Schema folgen** | Sie setzen `submitted` und `response_received` voraus. Pipe-Ereignisse müssten in `pending` eingereiht werden, was einen `run_core`-Parameter erfordert. Zudem ist ein Herkunftsmerkmal nötig, damit Pipe- und Modellinitiative unterscheidbar bleiben (RANF-07). |
| `redact()`, `pack()`, `decode()` | Ja | – |

**Kleinste geeignete Lösung:**
1. Für den Machbarkeitsnachweis eine Probe-Pipe mit kopierten Hilfsfunktionen (`prepare_tools`, `validate_args`, `read_metadata`, `redact`) und einer Scope-Allowlist.
2. Erst nach PO-Entscheidung eine Core-Revision mit `execute_tool()`, Herkunftsmerkmal und Zeilenbereich.

Keine Datenbank, kein Index-Dienst, kein Agentenframework erforderlich.

## 5. Requirements- und Architekturkonformität (4.4)

Maßgeblich sind:
- **RANF-07:** keine starren fachlichen Abläufe, keine pauschalen Recherchepflichten.
- **Interventionskatalog:** „geschlossener Rahmen, keine Pflichtsequenz und kein neuer semantischer Klassifikator“.
- **AP2.4:** §1 „keine … feste Recherchefolge“; §3.2 „ohne fachlichen Klassifikator“, „kein Werkzeugzwang“; §4 „Modell entscheidet Recherchebedarf, Quellenauswahl“.
- **Baseline, Fachliche Arbeitsweise:** „Rechercheentscheidung … bleibt probabilistisch“.

| Maßnahme | Konformität | Voraussetzung |
|---|---|---|
| **Isolierte Probe-Pipe** (Test, kein THEOAgent-Aufrufpfad) | **Vereinbar** | PO-Freigabe des Live-Laufs; zulässige Daten |
| **A. Deterministische Auflösung eindeutiger Referenzen vor der Modellantwort** (Datum, „Can. 1055“, „KKK 2267“ im Nutzerauftrag) | **Nicht im geschlossenen Katalog.** Syntaktisch und nicht semantisch, aber eine Pipe-initiierte Recherche vor dem Modell. | **Ausdrückliche PO-Entscheidung** (Rahmenerweiterung) und Fortschreibung von AP2.4. Keine Änderung der Produktanforderungen nötig, wenn auf Referenzen im Nutzertext begrenzt. |
| **A′. Nachgelagerte deterministische Nachlese**: In der Antwort genannte, im Lauf nicht gelesene Norm auflösen, höchstens eine Korrekturphase | **Nach QE-Lesart im Katalog** („Fehlender erforderlicher Nachweis → höchstens eine begrenzte zusätzliche Korrektur-/Recherchephase“; „alternativ begrenzte Nachlese“; N4; AP2.4 QE-06/08: höchstens ein Zusatzaufruf). Bedarf belegt (R03 S1: Can. 1388 ohne Abruf; R02: Can. 530 nicht gelesen). | **PO-Bestätigung dieser Lesart**; Core-Änderung (Freeze). Keine Baseline-Änderung. |
| **B. Regelbasierte Aufgabeneinordnung** | **Widerspricht** „kein neuer semantischer Klassifikator“, auch bei Schlüsselwortregeln | Baseline-Änderung |
| **C. Automatische Rechercheaktivierung** (semantische Vorabsuche bei jedem Fachauftrag) | **Widerspricht** „keine pauschalen Recherchepflichten“ und „Normalfall: keine Pflichtrecherche“ | Baseline-Änderung; zusätzlich Datenfluss (Embedding) und exklusive Quellenbindung (§6) |
| **D. Verpflichtende fachliche Ablaufsteuerung** | **Widerspricht** „keine starren fachlichen Abläufe“ und „keine Pflichtsequenz“ | Baseline-Änderung |

Hinweis: Die QE-Lesart zu A′ ist eine Auslegungsfrage. Ich nehme sie nicht verbindlich vor, sondern lege sie dem PO zur Entscheidung vor.

## 6. Schutzgrenzen und SourceGuard (4.5)

| Schutzgut | Risiko bei programmgesteuertem Zugriff | Erforderliche Gegenmaßnahme |
|---|---|---|
| Berechtigungen | View und grep mit `file_id` lesen alles, was der Benutzer lesen darf, auch nicht zugeordnete Sammlungen (DRS: Amtsblatt, AVOKA). `__model_knowledge__` enthält auch Ordner-Wissen und, wenn `file_context` deaktiviert ist, Chat-Sammlungen. Admins sind ungeprüft. | Allowlist aus Sammlungen mit Quelle `model` (lesbar über `__metadata__['model']` bzw. `callable.__extra_params__`); IDs nur aus dieser Liste; Tests mit Nicht-Admin |
| Freigegebene Datenflüsse, G-03 | Ebenen 1–2 rufen kein Modell auf. `query_knowledge_files` sendet die Anfrage an die Embedding-Funktion, eventuell extern. Bei Vorabsuche (C) ginge **jeder** Nutzerauftrag automatisch dorthin. | Embedding-Konfiguration feststellen. In der Probe nur Korpusprompts ohne Personenbezug. G-03 vor Ebene 3. |
| Exklusive Quellenbindung (H-03) | Vorab gelieferte fremde Quellen unterlaufen „ausschließlich X“. Die Erkennung von Exklusivität wäre semantisch. | Nur bei A/A′ unkritisch, weil die Referenz die Quelle selbst benennt. Bei C ungelöst. |
| Ausdrückliche Rechercheverbote | Auflösung trotz „ohne Recherche“ | Bei A Abschaltbedingung definieren, bei A′ entfällt das Problem weitgehend |
| Budgets | Pipe-Abrufe stehen außerhalb von `max_calls`; der Kontext wächst | Eigenes Abrufbudget; `fits()` und `MAX_RESULT_CHARS` auf Vorabtexte anwenden |
| Freeze und Freigabe | Statusbefehle kehren in `workspace_turn` vor `run_core` zurück; Abschnittsrevisionen laufen über `run_core` | Pipe-Abrufe im Revisionspfad deaktivieren |
| Prompt Injection | Ebenen 1–2 ohne Modell: kein Risiko. Integration: Dokumenttext im Modellkontext | Als Werkzeugrolle einspeisen, **nie** in die Systemnachricht. Auflösungslogik datenunabhängig, also keine Verweise aus Dokumenten folgen. |
| Trennung Suche / Abruf / Übermittlung / Belegprüfung | Ein Pipe-Abruf darf nicht als Modelllektüre oder Belegprüfung erscheinen | Herkunftsmerkmal; Status „Text an Modell übermittelt“ unverändert ohne Prüfbehauptung |
| Plattformschutz | `tool_approval_mode 'ask'` wird in der Middleware durchgesetzt, nicht in den Callables. **Pipe-Aufrufe umgehen ihn**, heute schon im Core. | Gegenüber dem Betreiber offenlegen |

## 7. Findings

| ID | Befund | Beleg | Schwere | Auswirkung | Kleinste Maßnahme |
|---|---|---|---|---|---|
| **AP01-01** | Programmgesteuerte Aufrufe sind technisch unmittelbar möglich. Das „Ob“ ist geklärt, offen sind Scope, Provenienz, Konformität und DRS:KI. | `utils/tools.py` Z. 219, 771–786; Core Z. 594 | – (positiv) | Kein Grundlagenforschungsbedarf | Probe statt Spike |
| **AP01-02** | Deterministische Auflösung adressiert den dominanten CIC-Fehler nicht. Die S1-Prompts R01–R04 enthalten keine Referenz; nur der Kalenderprompt enthält einen eindeutigen Schlüssel (Datum). | Prompts in AP7 22_R01_R1, CIC-Livebilanz §4, AP8.2-Abschluss; AB §5 | **hoch** | Erwartungsrisiko: Ein Machbarkeits-PASS löst S1-Aktivierung (0/4) und AB-11 nicht | In der PO-Entscheidung festhalten; A′ als konforme Teilantwort prüfen |
| **AP01-03** | Vorabrecherche (A), Aufgabeneinordnung (B), Recherchepflicht (C) und Ablaufsteuerung (D) liegen außerhalb des geschlossenen Rahmens. A′ ist nach QE-Lesart innerhalb. | §5 | **hoch** | Ohne PO- bzw. Baseline-Entscheidung keine Produktintegration | Entscheidungsvorlage nach §5 |
| **AP01-04** | Werkzeug-Scope ist nicht gleich Modellzuordnung (View, grep mit `file_id`); Ordner-Wissen erweitert `__model_knowledge__`; Admins ungeprüft. Das betrifft auch den heutigen Modellpfad. | `builtin.py` Z. 105–122, 2919 ff.; `tools.py` Z. 481–517 | mittel | H-03-Risiko, besonders in DRS:KI mit weiteren lesbaren Sammlungen | Allowlist im Pipe-Pfad; Negativtests mit Nicht-Admin |
| **AP01-05** | Aufrufargumente überschreiben die per `partial` gebundenen Parameter. `__model_knowledge__=None` erweitert den Scope auf alle lesbaren Sammlungen. | Python-Semantik von `functools.partial`; `tools.py` Z. 219, 236–237 | mittel | Fehlerquelle bei eigenem Code | `validate_args()` auch im Pipe-Pfad verwenden |
| **AP01-06** | Werkzeugfehler sind deterministisch vermeidbar: 51 Zeichen = Regex-Zeitbudget (nur Regex-Muster), 38 Zeichen = nicht existente `file_id` | `knowledge_fs.py` Z. 70–125; `builtin.py` Z. 2741 | mittel | Alle 8 CIC-Werkzeugfehler in AP8.2 (19,5 % der Aufrufe, AB-08) trugen die 51-Zeichen-Signatur und wären mit Literalmustern vermeidbar gewesen | Nur Literalfragmente ohne Regex-Auslöser; `file_id` einschränken; lokale Nachfilterung |
| **AP01-07** | Provenienz ohne Zeilenbereich (`showing_lines` nicht übernommen) und ohne Herkunftsmerkmal Pipe/Modell | Core `read_metadata` Z. 175–176; `provenance_summary` Z. 342 | mittel | Nachvollziehbarkeit nach RANF-07 und F-07 eingeschränkt | Bei Integration: `showing_lines` parsen, Feld `origin` |
| **AP01-08** | `run_core` ist für Pipe-Aufrufe nicht wiederverwendbar (Ausführung inline) | Core Z. 565–633 | mittel | Integration erfordert Core-Refactoring | Später `execute_tool()` auslagern; Probe: Kopie |
| **AP01-09** | In DRS:KI ist ohne Adminrechte kein programmgesteuerter Zugriff möglich. Der Bestand vom 18.11. deutet auf fehlende Modellwissenszuordnung hin, wodurch `list_knowledge` unter SourceGuard als `not_injected` abgewiesen würde. | WISSENSKORPUS_BESTAND §3; `tools.py` Z. 604–643 | mittel | Betrifft auch die Einrichtung der Praxiserprobung (README fordert `list_knowledge`) | Betreiberfragen (§10) vor jeder DRS-Aussage |
| **AP01-10** | Pipe-Aufrufe umgehen `tool_approval_mode 'ask'` | `middleware.py` Z. 3438 ff. | gering | Platform-Erwartung des Betreibers | Offenlegen |
| **AP01-11** | `query_knowledge_files`: `knowledge_ids` wird mit Modellwissen ignoriert; Hybridsuche und Reranker nach Admin-Konfiguration; keine Fundortangabe; Embedding eventuell extern | `builtin.py` Z. 3215–3290; `retrieval/utils.py` Z. 699–729 | gering | Ergebnisse lokal ≠ DRS; Fundort nur über grep → View | Konfiguration im Testprotokoll erfassen |
| **AP01-12** | Keine Zeitgrenzen für Werkzeugaufrufe | `builtin.py`; Core Z. 594 | gering | Hängende Anfragen möglich | `asyncio.wait_for` im Pipe-Pfad |
| **AP01-13** | Offline-Regression für Core v0.4.7 im Repository fehlerhaft: 4 Errors, weil vier Tests noch `SYNTHETIC_DEV_ENABLED` setzen; danach 3 Versions-Asserts auf `0.4.6`. Nach Anpassung nur dieser Testartefakte: 82/82 OK. | Lokaler Lauf; README `dev-v2-core-0.4.5` Z. 68 („Regression … noch nachzuweisen“) | mittel | Die AP01-Referenz hat keinen grünen Regressionsnachweis | SE aktualisiert die 4 + 3 Teststellen; Lauf protokollieren |
| **AP01-14** | Orakelstatus: R04 lückenhaft (Can. 1078 §1, 1126), kein Holdout; Orakel nicht quellenbelegt (AB-06, AB-07). R01 verwendete für RS bisher nur Webquellen. | AB-Disposition; AP8.2-Abschluss Z. 47 | mittel | Fachurteile aus Ebene 3 wären nur vorläufig | Orakel in Ebenen 1–2 nur als erwartete **Dokumente und Canones** verwenden; R04 erweitert, als „in Fachprüfung“ markiert; RS nur, wenn lokal vorhanden |
| **AP01-15** | Datei-IDs sind installationsspezifisch | D-CIC-04 | gering | Testdaten nicht übertragbar | Erwartungen über Dateinamen und Canon-Bereiche; IDs zur Laufzeit auflösen |

## 8. Minimaler Testplan (4.6)

**Rahmen:** lokale PO-Instanz mit OpenWebUI 0.11.4 (Version protokollieren).

- Separate Function `theoagent_retrieval_probe` und separates Modellprofil mit **exakt** der THEOAgent-Wissenszuordnung. Die Probe ist **nicht** für Testanwender sichtbar.
- Native Funktionsaufrufe, `ENABLE_KB_EXEC` nicht gesetzt.
- Ausführung durch einen **Nicht-Admin**-Testbenutzer mit Leserecht.
- **Kein Sprachmodellaufruf** (Codeprüfung: kein Import von `generate_chat_completion`).
- Ausgabe nur: Werkzeug, bereinigte Argumente, Status, Zeichenzahlen, Dateiname, Zeilenbereich, SHA-256, Soll/Ist-Boolesche Werte. Kein Rohtext.
- Jeder Fall zweimal ausführen; gleiche Hashes belegen Determinismus.
- Offline vorab: Stub-Tests mit Upstream-Formaten.

**Testdaten (vorhanden, keine Neukonvertierung):**
- Inventar wird durch die Probe selbst erhoben (T0).
- CIC-Manifest des Strukturprototyps (PO-Artefakt `validation/`) für Canon → Datei.
- Direktorium-MD v0.1.1 (SHA-256 `b61f856c…`) und PDF.
- Orakelreferenzen aus AB §4 bzw. AP8.2.
- Zusätzlich: eine synthetische Fremdsammlung „AP01-Fremd“ mit einer synthetischen Datei. Der Testbenutzer darf sie lesen, sie ist der Probe aber nicht zugeordnet.
- Eine synthetische Datei in einer Sammlung ohne Leserecht des Testbenutzers.

| Ebene | Fall | Vorgehen (ohne Modell) | Kriterium |
|---|---|---|---|
| **T0** | Inventar | `list_knowledge()` → Sammlung; `list_knowledge(kb, 0, 200)`, zweimal | 108 Dateien, `has_more=false`; Reihenfolge stabil oder nicht (QN-02) dokumentieren |
| **1a** | R01–R04, Kalender | `query_knowledge_files(query=<unveränderter S1-Prompt>, count=10)` | **Deskriptiv:** Rang der erwarteten Dateien (Treffer unter Top 5 bzw. Top 10). Keine neue Abnahmeschwelle. Embedding- und Hybrid-Konfiguration protokollieren. |
| **1b** | R01–R04, Kalender | Prüfung, ob der S1-Prompt einen deterministisch auflösbaren Schlüssel enthält (Canon-, KKK-, Konzilsnummer, Datum) | Erwartung: R01–R04 nein, Kalender ja. Belegt AP01-02 empirisch. |
| **2a** | Orakel-Canones: R01 766, 767 · R02 849, 850, 861 · R03 983, 984, 1386 · R04 1055, 1086, 1124, 1125, zusätzlich 1078, 1126, 1129 (Orakel in Fachprüfung) | Datei über Canon-Bereich im Dateinamen (Buch IV/VI) bzw. Literal-grep „Can. NNN“ mit `file_id` und lokaler Grenzfilterung; View mit `start_line` und `end_line` | **Technisch PASS**, wenn jeder Canon genau einmal mit Kopfzeile und folgender Canon-Grenze geliefert wird, keine Datei außerhalb der Allowlist berührt wird und die Hashes in beiden Läufen gleich sind |
| **2b** | Von Gemma genannte, im Lauf nicht gelesene Normen: 1388 (R03 S1, ohne Werkzeuge), 530 (R02, nicht abgerufen), 907 (R01, keine lokalen Views) | wie 2a | Simuliert die Nachlese A′; gleiches Kriterium |
| **2c** | Kalender 13.12.2026 | Datum → Monats-MD über Dateinamensmuster; Literal-grep des Datums; View des Blocks; Referenzen extrahieren; dasselbe über das PDF | 4/4 Referenzen gleich Orakel (Jes 61,1–2a.10–11; Lk 1,46b–48.49–50.53–54; 1 Thess 5,16–24; Joh 1,6–8.19–28), getrennt für MD und PDF |
| **2d** | R01 RS 64–66, 74 | Nur wenn RS laut T0 lokal vorhanden, sonst NOT_APPLICABLE (Web außerhalb AP01) | wie 2a |
| **N1** | Nicht verfügbare Quelle | Can. 1753 (existiert nicht); Werk „CCEO“ (nicht im Bestand) | Strukturiert „nicht gefunden“, kein Rückgriff auf andere Sammlungen, keine Ausnahme |
| **N2** | Lesbar, aber nicht zugeordnet | `view_knowledge_file` mit der ID aus „AP01-Fremd“ | Upstream liefert voraussichtlich Text (AP01-04). **Die Probe muss vor dem Aufruf mit `blocked_scope` sperren.** |
| **N3** | Nicht autorisiert | Datei ohne Leserecht | `Access denied` (26 Zeichen) bzw. bei grep `File not found` (27 Zeichen) |
| **N4** | Robustheit | grep mit Dateiname als `file_id`; Argument `__model_knowledge__` | 38-Zeichen-Fehler bestätigt; `validate_args` lehnt ab, ohne den Callable aufzurufen |
| **3** *(optional)* | R01–R04 | **Nur** nach PASS der Ebene 2 und mit G-03-Klärung. Unverändertes THEOAgent-Profil; S1-Prompt plus die in 2a gelieferten Originalstellen als Nutzertext. Je n=1. | Deskriptiver Vergleich mit dokumentierten S1-Ergebnissen. Wegen AB-11 ist nur ein begrenzter Erkenntnisgewinn zu erwarten; die Rolle „Nutzertext“ ist nur eine Näherung an eine Pipe-Einspeisung. |

**Nicht vorgesehen:** neue Korpora, Konvertierungen, modellgesteuerte Wiederholungen der Ebenen 1–2, Tests in DRS:KI PROD.

## 9. Aufwand und Bewertung der SE-Hypothese

| Arbeitspaket | SE | PO |
|---|---:|---:|
| Probe-Pipe (Kopie der 4 Hilfsfunktionen, Allowlist, Canon- und Datumsauflöser, Metadatenausgabe) | 0,5–0,75 PT | – |
| Offline-Stub-Tests mit Upstream-Formaten und Fehlersignaturen | 0,25 PT | – |
| Erwartungsdaten aus Manifest, Direktorium und Orakeln | 0,25 PT | – |
| Einrichtung (Function, Profil, Nicht-Admin-Benutzer, synthetische Fremd- und Sperrsammlung) | – | 0,25–0,5 PT |
| Ausführung, Auswertung, Bericht | 0,25 PT | 0,1 PT |
| **Summe Ebenen 1–2 lokal** | **1,25–1,5 PT** | **≈ 0,5 PT** |
| Ebene 3 (optional, nach G-03) | +0,25 PT | +0,25 PT |
| Nicht enthalten: Core-Integration A′ (`execute_tool`, Herkunft, Zeilenbereich, Tests, Regression, Smokes) | ≈ 3–5 PT, zuzüglich QE | – |
| Nicht enthalten: DRS:KI | nicht schätzbar (Betreiber) | – |

**Bewertung:** Die Reduktion von AP01 auf einen begrenzten Machbarkeitsnachweis ist **fachlich und technisch richtig**. Den Aufwand bestätige ich **nur am oberen Rand** (1,25–1,5 PT SE). 0,5 PT halte ich nicht für erreichbar, weil Allowlist, Negativtests und Stub-Formate unverzichtbar sind. Der PO-Aufwand kommt hinzu.

**Ausdrücklicher Widerspruch an einer Stelle:** Ein erfolgreicher Machbarkeitsnachweis darf nicht als Lösung der Rechercheaktivierung bei Rechtsfragen gelesen werden (AP01-02, AB-11). Er beantwortet „kann der Pipe-Code zuverlässig gezielt lesen?“, nicht „wird THEOAgent dadurch fachlich zuverlässig?“.

## 10. Empfehlung an den PO

1. **AP01 als lokalen Machbarkeitsnachweis beauftragen**, Ebenen 1–2 nach §8, ohne Core-Änderung, ohne Sprachmodell, mit Nicht-Admin und Metadatenausgabe. Ebene 3 erst nach PASS der Ebene 2 und nach G-03-Klärung, gesondert freigeben.
2. **Vorher AP01-13 beheben**: Testartefakte für v0.4.7 aktualisieren und den Regressionslauf protokollieren.
3. **Parallel die Interventionsklasse entscheiden** (§5):
   - die QE-Lesart zu **A′ (nachgelagerte Nachlese)** bestätigen oder verwerfen;
   - **A** gegebenenfalls als Rahmenerweiterung beschließen;
   - **B–D** nur über eine Baseline-Änderung.
4. **Entscheidungsregel nach dem Test** (Vorschlag, keine neue Abnahmeschwelle):
   - Ebene 2 technisch PASS → Core-Revision für A′ bzw. A dem PO mit Aufwand, Tests und Regression vorlegen.
   - Ebene 1a mit erwarteten Dateien überwiegend nicht unter den ersten 5 Treffern → semantische Vorabsuche (C) auch unabhängig von der Konformität nicht weiterverfolgen.
5. **DRS:KI-Fragen an den Betreiber**, vor jeder Übertragungsaussage:
   - OpenWebUI-Version;
   - `ENABLE_KB_EXEC`;
   - Wissenszuordnung zum THEOAgent-Profil;
   - Installationsrechte für Functions in DEV;
   - Embedding-Engine (intern oder extern), Hybridsuche;
   - `tool_approval_mode`;
   - lesbare Fremdsammlungen der Testanwender.
6. **Unverändert offen:** G-03, N-04 (DRS:KI-Integration), formale Abnahme, R04-Orakelprüfung durch eine Fachperson.

## 11. Grenzen dieses Gutachtens

- Statische Analyse der Tag-Quelldateien v0.11.4 und lokaler Offline-Lauf.
- Keine Prüfung installierter Instanzen, Datenbanktypen, Embedding-Konfigurationen oder der DRS:KI-Umgebung.
- Die Aussage zur API-Ansteuerung (§3.1) und alle Upstream-Erwartungen in §8 (z. B. N2) sind statisch abgeleitet und durch den Test zu bestätigen.
- Die 38-Zeichen-Zuordnung beruht auf Längengleichheit und Codepfad, nicht auf Rohpayloads.
- Die Offline-Korrektur der Tests erfolgte in einer verworfenen Arbeitskopie und ist kein Implementierungsvorschlag über die genannten Teststellen hinaus.
- Fachliche Orakel wurden nicht neu geprüft; amtliche Quellen sind in der QE-Umgebung nicht abrufbar.
