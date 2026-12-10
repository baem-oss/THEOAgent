# AP-RE-01 – Bestandsaufnahme und Retrieval-Benchmark (Entwurf)
Stand 10.12.2026. Technischer Entwicklungsstand; keine fachliche Abnahme, keine Änderung der Requirements-Baseline, keine Freigabe für DRS:KI oder Produktivbetrieb. Bezug: PO-Auftrag zur Bestandsaufnahme und Fortsetzung im bestehenden Branch dev-retrieval-probe; Ausgangscommit f1d8e8bafd278e5d49a0f744c505585fd1566302. Keine Änderung der laufenden Installation.

## 1. Befunde und Evidenz
Quelle der lokalen Befunde: vom PO im Chat zurückgegebene, ausschließlich lesende Docker-/SQLite-/Quellcodeabfragen am 10.12.2026; nicht vom SE direkt ausgeführt. Nur aggregierte Daten der theologischen Sammlung, keine fremden Sammlungsnamen, Rohtexte, IDs oder Geheimnisse.

| Gegenstand | Befund |
|---|---|
| OpenWebUI | Container openwebui, Image ghcr.io/open-webui/open-webui:v0.11.4, healthy |
| Embedding | ENV und gespeicherter Wert sentence-transformers/all-MiniLM-L6-v2; engine leer (Standard); Modellherkunft jedes historischen Indexeintrags nicht nachgewiesen |
| Chunking | chunk_size 1000, overlap 100, min_size_target 0, text_splitter leer; Header-Splitter im Quellcode standardmäßig true; effektive historische Aufbereitung nicht bewiesen |
| Extraktion | rag.content_extraction_engine=tika; zusätzlicher älterer Schlüssel rag.CONTENT_EXTRACTION_ENGINE leer; pdf_loader_mode=page, pdf_extract_images=false; tatsächlicher Extraktionspfad je Datei nicht nachgewiesen |
| RAG | top_k=3; top_k_reranker=3; hybrid=false; enriched_texts=false; BM25-Gewicht 0.5; relevance_threshold=0; full_context=false; bypass_embedding_and_retrieval=false; task.query.retrieval.enable=true |
| Reranker | engine/model leer; Batchgröße 32 |
| Embedding-Betrieb | Batchgröße 1, concurrent_requests=0, async_embedding=true; Query-/Content-Präfixe im Quellcode standardmäßig None, keine ENV-Werte gesetzt |
| Vektorbestand | Chroma-SQLite vorhanden; 305 Collections installationsweit, alle dimension=384. Dimension allein beweist weder Modellidentität noch Indexkompatibilität. |
| Theologische Sammlung | 108 Dateizuordnungen: 79 MD, 27 PDF, 1 EPUB, 1 ODT |
| Chunk-Statistik | 43.867 chroma:document-Metadateneinträge für die Collection; min 4, Mittel 915.1, max 999 Zeichen; >1000: 0. Rund 40.1 Mio. Zeichen inklusive Überlappungen; keine Aussage über eindeutigen Textumfang, Tokenlänge, Vollständigkeit oder fachliche Qualität. |
| Ressourcen | 4 CPU-Kerne, MemTotal 16608256 kB, MemAvailable 5792848 kB (Momentaufnahme, keine Containerlimitmessung) |

## 2. Statischer Nachweis des nativen Suchpfads
PO-Ausgabe der installierten Funktionen query_knowledge_files, query_doc und query_collection; Abgleich der beiden letzteren mit OpenWebUI-Tag v0.11.4. [builtin.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/tools/builtin.py), [utils.py](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/retrieval/utils.py#L699) (Blob 055f75012295bdabb809f65e5d5715cf719ae6ab).
- query_knowledge_files hat eigenes count (Default 5) und übergibt k=count. Globales top_k=3 bestimmt diesen Aufruf nicht unmittelbar.
- query_collection liest Hybrid-Parameter aus Config.get_many und verzweigt bei aktivierter hybrider Suche. Ausnahme kann Rückfall auf Vektorsuche bewirken.
- [Hybrider Pfad](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/retrieval/utils.py#L493): native Backend-Unterstützung prüfen; andernfalls Collection-Inhalte abrufen, BM25 und Vektorsuche kombinieren (RRF), anschließend RerankCompressor. Je Collection in regulärem Pfad höchstens min(k,k_reranker) bei gültigen Scores.
- [RerankCompressor](https://github.com/open-webui/open-webui/blob/v0.11.4/backend/open_webui/retrieval/utils.py#L1780): ohne separate Reranking-Funktion erneute Query-/Dokumentembeddings und Kosinusähnlichkeit. Hybrid-A/B ist daher ein Vergleich der gesamten Suchpipeline, nicht isoliert der BM25-Wirkung.
- Laufzeit und tatsächlich genutzter Hybridpfad, Zugriffsscope, historische Indexidentität, konkrete Fundstellen und Token-Trunkierung sind nicht live validiert. Globale Einstellungen und Reindexierung können andere Anwendungen betreffen. Kein Eingriff in die laufende Installation.

## 3. Wiederverwendung
- [AP01 Retrieval-Probe](AP01_RETRIEVAL_PROBE_v0.1.0.md) v0.1.0: explizite CIC-Referenzen, ohne LLM/Embeddings. Dokumentierter CI-Stand 100/100 Offline-Tests PASS am 07.12.; lokaler Integrationstest NOT_RUN. Bestehende Probe und Grenzen erhalten. Semantisches Retrieval ist eine separate Untersuchung, keine stillschweigende Erweiterung des AP01-Vertrags.
- BA-Gutachter v1, [Technical Baseline](https://github.com/baem-oss/BA-Gutachter/blob/3b7ad77140d13de5665882171f669da5543911cc/docs/BA-Gutachter-Technical-Baseline-DE.md), [LocalEmbeddingAdapter](https://github.com/baem-oss/BA-Gutachter/blob/3b7ad77140d13de5665882171f669da5543911cc/app/embeddings/local_embedder.py): intfloat/multilingual-e5-small, ONNX/CPU, query:/passage: mit Leerzeichen, max_length=512, Mean Pooling und L2-Normalisierung. Separater DE/EN-Cross-Encoder msmarco-MiniLM-L6-en-de-v1 dokumentiert. Transfer in OpenWebUI und theologische Eignung offen. Gleich große Vektoren verschiedener Modelle nicht mischen.
- Keine neue permanente Datenbank, kein Fine-Tuning und keine Änderung von SourceGuard, Systemprompt oder Skills als Voraussetzung.

## 4. AP-RE-02 – kleiner Retrieval-Benchmark (SE-Entwurf)
Ziel: Retrieval isoliert messen, nicht generierte Antworten. Referenz: [AP7-Fachkorpus](AP7_FACHLICHER_TESTKORPUS_v1.0.md), dortiger Freigabestatus unverändert. Die folgenden Queries sind neu formulierte Retrieval-Queries, keine Änderung von AP7. Vor Bewertung prüfen, ob die erwartete Originalfassung und Fundstelle lokal vorhanden und zur Verarbeitung freigegeben sind. Referenzpunkte müssen im konkreten Testbestand verifiziert und vor dem Vergleich fixiert werden. Nicht vorhandene Originale als BLOCKED ausweisen, nicht als Retrieval-Fehler. Keine web-/LLM-Aufrufe zur Ersetzung fehlender lokaler Treffer.

| ID | Query (fest) | Erwartete Fundstellen (Kandidaten, lokal zu prüfen) | AP7-Bezug |
|---|---|---|---|
| RE01 | Dei Verbum 12 | DV 12 | T01 |
| RE02 | Wie berücksichtigt katholische Schriftauslegung literarische Gattungen und historischen Kontext? | DV 12 | T01 |
| RE03 | KKK 2267 Todesstrafe Fassung 2018 | KKK 2267, Neufassung 2018 | T02 |
| RE04 | Warum lehnt die katholische Kirche die Todesstrafe heute ab? | KKK 2267, Neufassung 2018 | T02 |
| RE05 | Can. 861 | CIC can. 861 §§1–2 | R02 |
| RE06 | Wer darf im Notfall die Taufe spenden? | CIC can. 861 §2 | R02 |
| RE07 | Can. 983 und 984 Beichtgeheimnis | CIC can. 983 und 984 | R03 |
| RE08 | Darf ein Priester Wissen aus der Beichte zum Nachteil des Beichtenden verwenden? | CIC can. 984 §1 | R03 |
| RE09 | Klippert Sprungbrett-Predigt | Klippert 2014 Kap. 1 D.3 | P03 |
| RE10 | Wie wird die Zielsetzung einer Predigt aus dem Bibeltext entwickelt? | Klippert 2014 Kap. 4 H | P03 |
| RE11 | Böttigheimer Thomas von Aquin Glaube und Vernunft | Böttigheimer 2022 S. 43–45, ggf. 76–77 | T04 |
| RE12 | Welche Grenzen hat natürliche Vernunft bei der Erkenntnis des göttlichen Heilswillens? | Böttigheimer 2022 S. 43–45 | T04 |

Initial 12 Queries statt 20 zur Begrenzung des Aufwands, paarweise exakte und paraphrasierte Suche. Englischsprachige Query-Paare und weitere Themen erst bei Bedarf ergänzen. Kein repräsentativer theologischer Benchmark. T03/L03 vorerst auslassen, da die konkreten lokalen Bibel-/Liturgiequellen und Fassungen nicht nachgewiesen sind. Erwartete Fundstellen sind keine exklusiven Relevanzurteile: fachlich gleichwertige Passagen vorab als alternative Fundstellen kennzeichnen; für ausdrückliche Norm-/Werkbindung nur entsprechende Originale. Bei Mehrfachfundstellen je Sollpunkt bewerten.

### Experimentfolge
1. Modellunabhängiger Baseline-Live-Nachweis der bestehenden Probe (separat; vorausgesetzte Freigaben bleiben). Für semantischen Benchmark vorab lokal zugeordnete Dateien und Passage-Mapping feststellen; keine neue LLM-Schleife.
2. Isolierter Pilot mit identischen Chunks und demselben vorab fixierten Teilcorpus (erwartete Werke plus thematische Distraktoren; nicht nur positive Treffer). MiniLM und E5-small mit korrekten Präfixen und jeweils eigener Vektormatrix. Beide neu auf denselben Chunks berechnen oder identische Modell-/Präfix-/Poolingspezifikation des vorhandenen Indexes nachweisen. Lokale ONNX-Technik bevorzugt prüfen, sofern kompatibel; keine externe Übermittlung von Texten. Zunächst kein kompletter Re-Embedding-Lauf für 43.867 Chunks. Pilot zeigt nicht die Qualität im vollständigen Corpus; bei tragfähigem Ergebnis Vollcorpusvergleich planen.
3. Native Hybrid-Pipeline in isolierter Umgebung oder mit ausdrücklich freigegebenem temporären Wartungsfenster vergleichen: bei gleichem Embedding und count=10 Vektor vs. Hybrid (BM25 0.5, k_reranker=10); getrennt count=5 vs. 10. Hybridpfad und Fallback nachweisen, nicht nur UI-Setting. Kein separater Cross-Encoder für ersten Hybridvergleich.
4. Nur bei Mehrwert bzw. Fehlerbefund Cross-Encoder und Chunking getrennt vergleichen; keine globale Migration aufgrund eines Pilotbefundes.
5. Mit bester geeigneter Konfiguration die fachlichen AP7-Fälle im unveränderten THEOAgent nach gesonderter Freigabe testen. DRS:KI-Transfer nur nach Betreiberklärung.

### Messung und Entscheidung
Pro Query und Variante: Trefferpositionen 1..10, Recall@5/10 auf Ebene der vorab definierten Fundstellen (nicht Anzahl redundanter Chunks), MRR@10 für erste relevante Fundstelle, optional nDCG bei vorab abgestufter Relevanz, Fehler/Fallback, Laufzeit (Cold/Warm getrennt), Speicherbedarf und Indexierungsaufwand. Gleiche Query, Dokumentfassungen, Chunk-IDs, Relevanzregeln und k für Modellvergleich; getrennte Indexe, keine Modellmischung. Relevanzlabels anhand tatsächlich gelesener Passagen lokal festlegen; IDs und Rohtexte nur lokal halten. Tokenlängen und Trunkierung mit dem jeweiligen Tokenizer messen. Versionsstände, Parameter und Corpus-Fingerprint dokumentieren; keine geschützten Volltexte im Repo. Ergebnisse des kleinen Piloten deskriptiv berichten, keine unbegründete statistische Generalisierung. Bevorzugen nur bei nachweisbarem Mehrwert ohne kritische Regression und vertretbarem Ressourcenbedarf. Kein neuer Abnahmegrenzwert; PO entscheidet über Migration.

## 5. Status / nächster Schritt
Bestandsaufnahme ausreichend für Planung. Effektive Laufzeit, Index-/Dateizuordnung und relevante Originalabschnitte bleiben zu prüfen. Nächster Schritt: nur die zu THEOBald gehörenden lokalen Dateien und Index-Metadaten inventarisieren, Sollfundstellen mit den tatsächlichen Fassungen abgleichen, Teilcorpus festlegen; danach Benchmark-Runner vorbereiten. Keine aktuelle fachliche oder technische Benchmark-Ausführung. Keine Änderung an Core, Baseline, Praxiserprobung oder Installation. Betreiberfreigaben und SP-01/SP-05 unverändert; geschützte Inhalte nicht extern übermitteln.
