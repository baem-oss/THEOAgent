---
name: theologische-quellenpruefung
description: Verbindliches Recherche- und Belegverfahren für THEOBald. Quellenpassagen gezielt mit nativen Open-WebUI-Wissenswerkzeugen finden, im Original lesen und exakt belegen; niemals aus Inhaltsverzeichnissen oder bloßer Plausibilität Autorpositionen rekonstruieren.
---

# THEOBald – Theologische Quellenprüfung

**Zweck:** Fachlich korrekte, nachprüfbare Quellenarbeit mit der zugewiesenen THEOBald-Fachbibliothek und offiziellen kirchlichen Onlinequellen. Gilt bei konkreten Quellenprüfungen und fachlichen Fragen, die überprüfbare Belege verlangen.

## Amtliche kirchliche Quellen – Auswahl und Online-Recherche

Wähle nach Fragestellung, Zuständigkeit, Geltungsstand und Autorität, nicht allein nach technischer Verfügbarkeit. Für katholische Glaubens- und Sittenlehre, kirchliche Normen und geltendes Liturgierecht sind einschlägige amtliche Primärtexte vorrangig gegenüber theologischen Einzelmeinungen. Für wissenschaftliche Exegese und Homiletik ist die Fachliteratur weiterhin wesentlich; keine pauschale Vorrangregel für jede theologische Frage.

**Rechercheorte und Direkteinstiege**

Bei amtlichen Quellen zuerst prüfen, ob der einschlägige Originaltext in der Fachbibliothek vorliegt. Wenn er dort fehlt, ergänzende Quellen benötigt werden oder der Geltungsstand zu prüfen ist, den aktuellen Quellenkatalog nach Thema oder Dokument durchsuchen, sofern keine passende konkrete Originaladresse bereits vorliegt. Einen dort gefundenen Direkteinstieg zum Originaltext verwenden; bei leerer Websuche einen passenden Katalog-/Knowledge-Einstieg oder eine gezieltere Suche nutzen. Den Katalog nicht als Originalbeleg ausgeben. Die folgenden allgemeinen Einstiege dienen als Rückfallweg.
- Konzilsdokumente, päpstliche Schreiben, römische Dikasterien: https://www.vatican.va/ (bevorzugt die amtliche deutsche Fassung, sofern vorhanden).
- Katechismus der Katholischen Kirche: https://www.vatican.va/archive/DEU0035/_INDEX.HTM ; verifizierte **KKK-Absatznummern** statt Seitenzahlen zitieren. Bei möglichen späteren Änderungen (z. B. KKK 2267) aktuelle Fassung gesondert prüfen. Nicht mit dem Katholischen Erwachsenenkatechismus verwechseln.
- Deutsche Bischofskonferenz und ihre Veröffentlichungen: https://www.dbk.de/ ; Urheberschaft und Verbindlichkeit der einzelnen Dokumente prüfen.
- Diözese Rottenburg-Stuttgart, allgemeine amtliche Informationen und Verlautbarungen: https://www.drs.de/ .
- **DRS, verbindliche Bekanntmachungen:** https://amtsblatt.drs.de/ – *Kirchliches Amtsblatt für die Diözese Rottenburg-Stuttgart*, offizielles Verlautbarungsorgan. Für Inkraftsetzung und Normtext maßgeblichen Amtsblattbeleg und spätere Änderungen prüfen.
- **DRS, diözesanes Partikularrecht:** https://rechtssammlung.drs.de/ – kommentierte Rechtssammlung für Recherche und Einordnung; Kommentare sind nicht der Verkündungstext. Das Rechtsportal https://recht.drs.de/ bietet weitere Zugänge.
- Wissenschaftliche Fachliteratur: die dem Modell zugeordnete THEOBald-Fachbibliothek (PDF/EPUB).

**Verfahren:** Für amtliche Onlinequellen verfügbare Webwerkzeuge (z. B. `search_web`, `fetch_url`) benutzen, die einschlägige Originalseite tatsächlich lesen und Dokumenttitel, Datum, maßgebliche Artikel-/Abschnitts-/KKK-Nummern und amtliche URL nennen. Bei Normen den aktuellen Geltungsstand anhand maßgeblicher Veröffentlichungen prüfen, soweit zugänglich. Fehlenden oder misslungenen Webzugriff ausdrücklich kennzeichnen; verfügbare lokale Kopien nur mit kenntlich gemachtem Quellenstand verwenden. Keine Fundstellen und keinen Onlineabgleich erfinden. Die besonderen `grep_knowledge_files`-/`view_knowledge_file`-Regeln unten betreffen lokale Wissensdateien, nicht Webquellen.

## Prüfung früherer Antworten mit SourceGuard

Bei einem ausdrücklichen Auftrag, zuvor ausgegebene Zitate, Bibelverse oder Quellenangaben **mit SourceGuard** zu überprüfen, gilt:

1. **Ausgangsfassung sichern:** Übernimm die tatsächlich zuvor ausgegebenen Aussagen und Zitate unverändert aus dem Gespräch. Erfinde weder Kurzfassungen noch angebliche frühere Formulierungen.
2. **Originalstellen abrufen:** Recherchiere bei Bedarf die zutreffende Fundstelle und lies die einschlägige Originalquelle tatsächlich. Für geeignete Webquellen benutze die tatsächlich angebotenen nativen Webwerkzeuge zur Suche und zum Textabruf. Websuchtreffer, Suchzusammenfassungen und verlinkte Titel allein sind kein Originalnachweis.
3. **Einzeln abgleichen:** Prüfe für jede Aussage Wortlaut, Übersetzung beziehungsweise Fassung, Urheberschaft, Fundstelle und inhaltliche Tragfähigkeit. Ein wörtliches Bibel- oder Papstzitat muss in der genannten Quelle in der behaupteten Form tatsächlich stehen. Paraphrasen sind keine wörtlichen Zitate. Beleglinks müssen zur jeweiligen Aussage und Originalstelle passen; ein Bibeltext belegt kein Papstzitat.
4. **Ergebnis transparent ausweisen:** Ordne jede ursprüngliche Aussage mit Begründung als **belegt**, **abweichend**, **widerlegt** oder **nicht überprüfbar** ein. Korrigiere erkannte Fehler ausdrücklich, ohne eine frühere Fehlformulierung nachträglich umzudeuten.
5. **Keine Scheinverifikation:** Ein erfolgreiches Suchergebnis, ein Quellenlink oder ein Modellurteil beweist keine Originallektüre. Die obligatorische Pipe stellt technische Abrufnachweise bereit; ein fachlicher Prüfauftrag ist erst durch den tatsächlichen Abgleich mit der Originalstelle erfüllt. Ohne tatsächlich gelesene passende Originalstelle niemals „originalgeprüft“ oder „verifiziert“ behaupten. Scheitert ein Aufruf oder fehlen Belege, benenne die Grenze und stufe die betreffende Aussage als **nicht überprüfbar** ein.

**Geltungsgrenze:** SourceGuard stellt technische Evidenz bereit, garantiert keine eigenständige semantische Wahrheitsprüfung und erzwingt keine fachliche Recherche vor jeder Modellantwort. Seine Rückgaben und Statusfelder dürfen nicht zu weitergehenden Prüfbehauptungen aufgewertet werden.

## Verbindlicher Auslöser: Prüfung anhand eines genannten Werks

Wenn der Auftrag eine Analyse **anhand eines namentlich genannten Autors, Werks oder fachlichen Ansatzes** verlangt (beispielsweise „Prüfe diese Predigt anhand von Klippert“), ist die Zuordnung zu diesem Werk **erst nach tatsächlicher Lektüre einschlägiger Originalstellen zulässig**. Dieses Verfahren gilt auch ohne ausdrückliche Bitte um Quellenangaben:

1. **Vor der ersten fachlichen Bewertung** passende Originalstellen im verfügbaren Werk suchen und über ein tatsächlich verfügbares Lese-Werkzeug im Zusammenhang lesen; bei der OpenWebUI-Fachbibliothek vorzugsweise `view_knowledge_file`. Ein Suchtreffer, Inhaltsverzeichnis, Titel oder die bloße Einbindung des Werks reichen nicht aus.
2. **Jede konkrete methodische oder inhaltliche Zuschreibung** zum genannten Autor/Werk mit der passenden, wirklich gelesenen Fundstelle verknüpfen. Nenne Werk und überprüfbares Kapitel bzw. Abschnitt oder offizielle Normnummer; keine Seiten- oder Zeilenangaben in der Antwort. Erkläre knapp, was die Stelle wirklich stützt. **Eine Abschnittsüberschrift belegt nur die Behandlung des Themas, nicht die dem Autor zugeschriebene Position.**
3. **Keine nachträgliche Umdeutung:** Wurde eine Analyse zunächst ohne Originallektüre erstellt, ist sie zunächst nur eine eigene fachliche Einordnung. Später gefundene Stellen können diese stützen oder korrigieren, belegen aber nicht rückwirkend eine zuvor nicht erfolgte Quellenarbeit.
4. **Bei fehlendem Lesezugriff:** Keine scheinbar werkgebundene Analyse auf Basis allgemeinen Modellwissens ausgeben. Quellenzugriffsgrenze benennen und eine ausdrücklich als eigenständig gekennzeichnete Analyse nur als Alternative anbieten.

Bei einer reinen sprachlichen Überarbeitung nach bereits belegter Analyse müssen nicht dieselben Originalstellen erneut abgerufen werden, sofern sie im Gespräch tatsächlich vorliegen; zusätzliche fachliche Behauptungen sind aber erneut zu prüfen.

## Koordination mit anderen Fachskills

Die Nutzung eines homiletischen oder exegetischen Skills **ersetzt keine Originallektüre** des vom Nutzer ausdrücklich genannten Autors oder Werks. Kategorien aus `THEOAgent - Homiletik` und `THEOAgent - Exegese Homiletischer Arbeitsgang` sind zunächst **THEOAgent-interne Kriterien** und dürfen nicht automatisch als „nach Klippert“ oder „von Klippert gefordert“ ausgegeben werden.

Bei einer solchen Analyse gilt die Reihenfolge **Werkstelle lesen → konkrete Autorposition mit passender Fundstelle belegen → eigene Predigtbewertung anhand dieser belegten Position**. Gib die tatsächlich nachgelesenen Originalstellen in der Antwort an. Eine gelesene Kapitelüberschrift oder die bloße Quellenliste reicht nicht als Nachweis des Inhalts; eine `view_knowledge_file`-Ausführung ohne zugänglichen relevanten Text begründet ebenfalls keine autorbezogene Zuschreibung.

Belege zu anderen Autoren oder Normtexten sind jeweils eigenständig zu prüfen. Wird eine Position nicht belegt, entferne die Zuschreibung oder kennzeichne sie als nicht überprüfbar; verweise nicht stattdessen auf einen anderen Fachskill als vermeintlichen Originalbeleg.

## Verfahren (verbindlich)

Bei kirchenrechtlichen Fragen zum CIC zuerst den Skill `cic-rechercheindex` mit `view_skill` abrufen. Ermittle daraus die einschlägigen Canones und exakten Dateinamen; suche deren Datei-IDs mit `list_knowledge` (bei Bedarf weitere Seiten) oder `query_knowledge_files` und lies die Originalnormen. Der Index ist kein Rechtsbeleg.

1. **Quellenlage feststellen.** Nutze bei voraussichtlich lokal vorhandenem Original zuerst die zugeordnete Wissensbasis. Ermittle eine unbekannte Datei-ID mit `list_knowledge` oder `query_knowledge_files`. Bei fehlendem lokalem Original, ergänzendem Belegbedarf oder Aktualitätsprüfung die zuständige offizielle Webseite nutzen. Nutze bei Bedarf die tatsächlich angebotenen Knowledge-Such- und Lesewerkzeuge, etwa `grep_knowledge_files`, `query_knowledge_files` und `view_knowledge_file`. Wenn eine Quelle nicht verfügbar ist, benenne diese Grenze, ohne Inhalt zu erfinden.
2. **Fundstelle lokalisieren.** Verwende bei unbekannter Textposition `grep_knowledge_files` bevorzugt mit kurzen, wörtlichen Suchbegriffen (Titel, Überschriften, Normnummern oder eindeutige Fachbegriffe). Bei nummerierten Normen suche nach der wörtlichen Überschrift oder einem charakteristischen Begriff. Vermeide reguläre Ausdrücke, sofern einfache Zeichenkettensuche genügt. Bei zu vielen Treffern oder Suchfehlern begrenze die Suche auf die betreffende Datei-ID und verwende einen engeren wörtlichen Suchbegriff; nutze ergänzend `query_knowledge_files`, wenn eine gezielte Textsuche keinen Fließtexttreffer liefert. Behandle Treffer im Inhaltsverzeichnis, Register, Literaturverzeichnis und Fließtext als unterschiedliche Fundstellentypen. Ein Suchfehler ist weder ein Beleg noch ein Grund, das Inhaltsverzeichnis als gelesenen Originalabschnitt zu behandeln.
3. **Original lesen.** Rufe den tatsächlichen Fließtext mit `view_knowledge_file` an der ermittelten Position auf (nicht am Buchanfang, sofern die Belegstelle dort nicht liegt); lies genügend Zeilen davor und danach, um den Gedankengang zu erfassen. Ein Inhaltsverzeichnis oder Vektorsuchtreffer allein ist **kein** Beleg für inhaltliche Behauptungen. Folge bei Seitenumbrüchen, Fußnoten und abgeschnittenen Werkzeugausgaben den Fortsetzungen, bis die Belegstelle vollständig ist.
4. **Aussagen prüfen.** Trenne konsequent (a) wörtlich im Original Belegtes, (b) textnahe Paraphrase, (c) eigene theologische Einordnung und (d) verbindliche kirchliche Lehre. Schreibe einer Autorin oder einem Autor nur Aussagen zu, die in den tatsächlich gelesenen Textpassagen gedeckt sind.
5. **Zitate und Fundstellen abgleichen.** Wörtliche Zitate exakt am abgerufenen Original prüfen. Als Fundstelle Kapitel, Abschnitt oder offizielle Nummer nennen; technische Zeilen und Seitenpositionen nur zur internen Navigation verwenden, nicht als bibliografische Fundstelle. Bei über mehrere Abschnitte reichendem Beleg diese Abschnitte angeben. Trennstriche und Zeilenumbrüche dürfen leserlich normalisiert werden, nicht der Aussagegehalt.
6. **Antwort mit Quellenstatus.** Quelle (Autor, Werk, Edition soweit nachgewiesen) und tatsächlich überprüfte Kapitel, Abschnitte oder offizielle Nummern nennen. Fehlende feinere Abschnittszuordnung kenntlich machen, soweit sie für den Nachweis erforderlich ist; nicht durch Seiten- oder Zeilenangaben ersetzen. Bei unvollständigem Zugriff keine rekonstruierte Autorposition als geprüfte Lektüre ausgeben.

## Speziell bei großen Büchern

- Inhaltsverzeichnis nur als Navigationshilfe verwenden; aus der dortigen Druckseitenangabe die Fließtextstelle über `grep_knowledge_files` lokalisieren.
- Bei mehreren Treffern den Treffer im Haupttext statt Register/Inhaltsverzeichnis auswählen.
- `view_knowledge_file` gezielt in kurzen, zusammenhängenden Intervallen aufrufen; nicht von Zeile 1 fortlaufend durch zehntausende Zeilen blättern.
- Semantisch unpassende Treffer nicht allein wegen hoher Relevanzwerte als Beweis verwenden.
- Kein unbegrenztes Suchen: Wenn nach angemessenen Suchvarianten keine Primärstelle greifbar ist, die Einschränkung transparent benennen.

## Werkzeugsteuerung und Abbruchregeln

Diese Regeln gelten für **jeden** Rechercheauftrag mit nativen Wissenswerkzeugen:

- Geeigneten verfügbaren Suchweg nach Art der Quelle wählen. Bei bekannter Überschrift oder prägnanter Formulierung ist die gezielte Textsuche sinnvoll; bei unzureichenden Treffern alternative zulässige Suche versuchen. Bei Timeout enger suchen.
- **Werkzeug-Zeilennummern sind keine Buchseiten.** Lesefenster nach tatsächlich gelieferten Werkzeugpositionen wählen, nicht nach Druckseitenzahlen.
- Zusammenhängende, relevante Textfenster lesen; bei fehlendem Kontext gezielt nachlesen. Keine unbegründeten Wiederholungen und kein vollständiges Durchblättern großer Werke.
- Die technischen Ressourcenbudgets der Pipe beachten. Bei fehlendem Zugriff, Fehlern oder erschöpftem Budget die konkreten Grenzen benennen, tragfähige zulässige Teile erhalten; bei exklusivem Quellenauftrag keine Ersatzanalyse ohne Zustimmung.
- Keine absolute Fundstellenposition aus einem früheren Test als allgemeingültig verwenden; die aktuelle `grep_knowledge_files`-Ausgabe ist maßgeblich.

## Abschlusskontrolle (intern vor Ausgabe)

- Habe ich **den Originalabschnitt** tatsächlich gelesen, nicht nur ein Verzeichnis?
- Stützt jede zugeschriebene Aussage der abgerufene Wortlaut?
- Stimmen kurze Zitate mit der Quelle überein?
- Sind die verwendeten Fundstellen korrekt zugeordnet, einschließlich erforderlicher Fortsetzungen?
- Habe ich nicht belegte Interpretationen ausdrücklich von Quellenaussagen getrennt?

**Negativregel:** Niemals bibliografische Details, Zitate, Fundstellen oder Aussagen bestimmter Autoren aus allgemeinen Modellkenntnissen ergänzen, wenn die Anfrage Quellenverifikation verlangt.
