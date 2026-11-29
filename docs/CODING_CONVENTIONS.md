# THEOAgent – Coding-Konventionen

Stand: 29.11.2026. Verbindliche PO-Vorgabe im Projektchat; dokumentiert auf dev-v2. Keine Änderung der Requirements-Baseline.

## Programmkopf

Jede Programmdatei (einschließlich Tests, Skripten und Functions) enthält Name, Funktion und Version. Funktionsbeschreibung in deutscher Sprache. Technisch erforderliche Metadatenfelder, insbesondere OpenWebUI title, description und version, bleiben erhalten und konsistent.

## Kommentare

Quellcode-Kommentare einschließlich Inline-Kommentaren und Docstrings in deutscher Sprache. Wesentliche Funktionen, nicht offensichtliche Anweisungen, Schutzgrenzen und Fehlerpfade nachvollziehbar erläutern. Keine redundanten Kommentare. Schnittstellenbezeichner, externe API-Verträge und etablierte technische Namen unverändert lassen. Modellprompts sind keine Quellcode-Kommentare.

## Anwendung

Bei neuer Entwicklung und Überarbeitung verbindlich anwenden. Aktive Core- und Testdateien nachziehen, historische freigegebene Artefakte nicht rückwirkend verändern. Reine Kommentierungsänderungen von funktionalen Änderungen trennen; Syntax und Regressionstests anschließend prüfen und geprüfte Dateistände dokumentieren.
