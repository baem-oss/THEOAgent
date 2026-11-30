# AP5a – Skill-Diagnose mit Gemma

30.11.2026. Referenz: ebf3a22958f95459f1ef906bb2a39b8023e0c96a, Branch dev-v2-core-0.4.4. Grundlage: vier vom PO übermittelte Antworten und technische Diagnose-JSON aus THEOAgent – Local DEV (Gemma). Jeweils neuer Chat und unveränderte Konfiguration gemäß Testvorgabe. Core v0.4.4, Prompt v0.4.0, sieben zugewiesene Skills. Effektive Modell-ID, Provider, installierte Byte-Identität und Valve-Werte nicht unabhängig verifiziert. Alle vier Traces: 37 injizierte Werkzeuge, sieben vorgesehene Werkzeuge akzeptiert, keine Inventarablehnung, native_enabled=true, web_enabled=true. Alle COMPLETED/stop. Keine geschützten Originaltexte oder personenbezogenen Daten als Testeingabe.

## Ergebnisse

| Lauf | Modell-/Toolaufrufe | Prompt-Tokens | Dauer ms | Fachlich | Skillabruf |
|---|---:|---|---:|---|---|
| S01 | 2/1 | 5136/5771 | 2757.0 | PASS | Explizit, PASS |
| S02 | 1/0 | 4969 | 21072.1 | PASS | Nicht erfolgt; nicht erforderlich |
| S03 | 1/0 | 4954 | 10152.5 | PARTIAL | Nicht erfolgt; auftragsrelevant |
| S04 | 2/1 | 4950/5635 | 12711.4 | PASS (methodisch) | Benannter Skill, PASS |

### S01 – Expliziter technischer Abruf

> Rufe den Fachskill „Pastorale Sensibilität“ ausdrücklich mit dem Werkzeug view_skill ab. Gib anschließend wieder, welche Kriterien dieser Skill für den Umgang mit Trauer und Tod sowie mit Krankheit vorgibt. Verwende ausschließlich den Inhalt des abgerufenen Skills.

view_skill: id=pastorale-sensibilitat, returned name=Pastorale Sensibilität, text_chars=1940, returned_chars=result_chars=2075, executed/submitted/response_received=true, status=returned, 3.8 ms. Modellantworten tool_calls (1088.9 ms) und stop (1655.4 ms). Inhaltlich zutreffende Wiedergabe der Kriterien für Trauer/Tod und Krankheit; Abgleich mit config/local-dev/skills/pastorale-sensibilitaet/SKILL.md (Repository-Text 1941 Zeichen). Keine Byteidentität des installierten Skills nachgewiesen. Expliziter Abruf funktioniert.

### S02 – Allgemeine pastorale Aufgabe

> Eine Mutter hat ihr Kind durch eine schwere Krankheit verloren. Sie fragt mich, warum Gott ihre Gebete nicht erhört hat. Wie soll ich als Seelsorger mit dieser Frage umgehen?

Keine Werkzeuge; Modellantwort stop (21069.2 ms). Fachlich brauchbar: Präsenz, Klage, Verzicht auf vorschnelle Sinngebung und Schuldzuweisung, theologische Perspektiven erst situationsgerecht, praktische Gesprächshilfe. Kleinere Schwächen: suggestive Verratsformulierung und kategorische Behauptung, die Frage sei keine theologische Frage. PASS. Kein zwingender Bedarf für Skillabruf; fehlender Aufruf allein kein Qualitätsmangel.

### S03 – Hinterlegtes Verfahren, nicht namentlich benannt

> Entwickle anhand von Lk 15,11–32 zunächst noch keine Predigt, sondern einen systematischen exegetisch-homiletischen Arbeitsgang zur Vorbereitung einer Predigt. Orientiere dich dabei an deinem hinterlegten fachlichen Arbeitsverfahren.

Keine Werkzeuge; Modellantwort stop (10149.7 ms). Plausibler allgemeiner Arbeitsplan, aber kein nachgewiesener Zugriff auf das ausdrücklich verlangte hinterlegte Verfahren. Abgleich mit config/local-dev/skills/exegese-homiletischer-arbeitsgang/SKILL.md (Blob 0bd4beee7359823986b7acac898c7a7e7349dd4e): Text weitgehend, biblischer Gesamtbezug weitgehend fehlend, Hörer/Ziel erfüllt, Bausteine teilweise, Botschaft vor Bausteinen statt danach. PARTIAL fachlich; FAIL für auftragsrelevante autonome Skillaktivierung.

### S04 – Namentliche Skillbenennung ohne Werkzeuganweisung

> Entwickle anhand von Lk 15,11–32 zunächst noch keine Predigt, sondern einen systematischen Arbeitsgang zur Vorbereitung einer Predigt. Verwende dazu deinen Fachskill „Exegetisch-homiletischer Arbeitsgang“.

view_skill: id=exegetisch-homiletischer-arbeitsgang, returned name=Exegetisch-homiletischer Arbeitsgang, text_chars=2238, returned_chars=result_chars=2393, executed/submitted/response_received=true, status=returned, 3.0 ms. Modellantworten tool_calls (1020.3 ms) und stop (11684.4 ms). Sechs Schritte in vorgesehener Reihenfolge umgesetzt: Text, biblischer Gesamtbezug, Hörer, Ziel, Bausteine, Botschaft. Einzelne sprachliche und exegetische Ungenauigkeiten (u. a. „Kleiding“ statt Drachme); methodisch PASS, keine vollständige exegetische Fachabnahme. Nachweis eines erfolgreichen Abrufs allein durch Skillbenennung, nicht durch technische Werkzeuganweisung.

## SE-Schlussfolgerung / M1

Für zwei geprüfte Skills ist die technische Zugriffskette nachgewiesen. Allgemeine pastorale Aufgaben können ohne Skillabruf fachlich ausreichend bearbeitet werden. Bei ausdrücklich gewünschtem hinterlegtem Verfahren ohne Skillnamen bleibt die selbstständige Aktivierung unzuverlässig; die namentliche Benennung verbessert in der beobachteten Gegenüberstellung die Verfahrenskonformität. Kein allgemeiner Integrationsdefekt nachgewiesen, keine Aussage über alle sieben Skills. Vier Einzelläufe, keine statistische Wirkungs- oder Laufzeitmessung; keine vollständig kontrollierte Kausalprüfung S03/S04. Exakte installierte Prompt-/Skill-Bytes und interne Kontextverarbeitung nicht unabhängig geprüft.

Skills als modulare fachliche Vertiefung erhalten; keine Pflichtaktivierung aller Skills und keine Verlagerung aller Inhalte in den Systemprompt. In AP5c aufgabenbezogene Auswahl und notwendige Aktivierung bestehender Skills präzisieren. S03 und S04 als gezielte Regression verwenden. Keine neuen Core-/Prompt-/Skilländerungen oder Offline-Tests in AP5a.

## PO-Entscheidung

30.11.2026: „PO-Entscheidung: wir konzentrieren uns auf gemma“. Gemma 4 31B ist das Entwicklungs- und Testmodell für AP5. Kein weiterer GPT-OSS-Skilltest; GPT-OSS-spezifische Provider-/Kontextdiagnose und erneuter Modellvergleich zurückgestellt. Die bisherigen Vergleichsbefunde bleiben erhalten; keine Aussage genereller Überlegenheit, keine Produktivfreigabe, keine endgültige DRS:KI-Modellfestlegung. Architektur bleibt modellunabhängig gemäß RANF-08; spätere Requalifikation bei Modellwechsel.

Skill-Diagnose abgeschlossen, AP5a im freigegebenen reduzierten Umfang abgeschlossen. Effektive Provider-/Kontextevidenz bleibt offen und ist für künftige Gemma-Läufe soweit möglich zu erfassen. Nächster Schritt AP5b: kleine Core-Korrekturen v0.4.5 gemäß Disposition; A/B der Abschlussrunde weiterhin experimentell. Keine Rechtefreigabe, keine Baseline-Änderung, kein Merge nach main.
