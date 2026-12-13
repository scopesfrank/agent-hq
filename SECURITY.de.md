🌐 [English](SECURITY.md) · [Deutsch](SECURITY.de.md)

# Sicherheit und Redaktionsrichtlinie

Agent HQ wird als **sanitisierte technische Fallstudie** veröffentlicht. Der Produktiv-Quellcode
bleibt privat. Diese Seite benennt genau, was ausgeschlossen ist und wie die veröffentlichten
Artefakte geprüft werden.

## Was bewusst nicht in diesem Repository ist

- **Produktiv-Quellcode.** Die Node-Bridge, die Three.js-Szene, die Minigames und die Agenten-
  Konfiguration werden nicht veröffentlicht. Dieses Repository enthält nur Dokumentation,
  Diagramme und sanitisierte Assets.
- **Secrets.** Keine API-Keys, Tokens, `.env`-Dateien oder Credentials irgendeiner Art. Der
  Modell-Key wird im Produkt serverseitig aufgelöst und wechselt nie in den Browser.
- **Betreiber- und absolute Pfade.** Keine lokalen Dateisystempfade, keine Home-Verzeichnis-Pfade,
  keine Maschinennamen.
- **Session- und Kanal-IDs.** Keine Session-IDs, keine Kanal-IDs, kein Nachrichteninhalt, keine
  Modell-Prompts oder -Ausgaben.
- **Personenbezogene Daten.** Keine persönlichen Notizen, keine Kontaktdaten, keine Namen Dritter.
- **Rohdaten.** Keine Datenbank-Dumps, keine Aufgabentexte, keine Logs. Kennzahlen sind nur
  aggregierte Zählungen (siehe [operations-metrics.de.md](docs/operations-metrics.de.md)).

## Unkenntlichmachung der Demo-Aufnahme

Die Bildschirmaufnahme und die Screenshots würden unbearbeitet Flächen zeigen, die
aufgabenspezifischen Text tragen können: den Session-Monitor (letzte Zeilen einer echten Session),
das Thought Board, die Kanban-Karten und den Chat. Vor jeder Veröffentlichung einer Aufnahme:

1. Jede Tafel, jeder Monitor und jedes Overlay, das persönliche Notizen, Daten Dritter, lokale
   Dateipfade oder Zugangsdaten zeigt, wird **unkenntlich gemacht** (verdeckt oder verwischt).
2. Flächen, die nur **Agenten-Identität und -Status** zeigen (Name, Rolle, Badge, Position) sowie
   eigene Aufgabentitel des Betreibers, werden nach Prüfung unbearbeitet gezeigt.
3. Die Aufnahme wird gegen diese Richtlinie geprüft und vom Betreiber freigegeben, bevor sie
   veröffentlicht wird.

Die Screenshots in `assets/` werden nach denselben Regeln geprüft.

## Pre-Publish-Scan

Vor jedem öffentlichen Push wird der Arbeitsbaum (lesend) geprüft auf:

- Secret-Muster (API-Keys, Tokens, private Schlüssel),
- absolute Pfade (Home-Verzeichnis- und Laufwerkspfade),
- Kanal- und Session-ID-Muster,
- verbotene Dateitypen (`*.mp4` außer der geprüften Demo, `*.db`, `*.wav`, `*.safetensors`, `*.glb`),
- Em-Dashes in der Doku (Hausstil nutzt "-").

`git ls-files` wird geprüft, um nur erwartete Typen zu enthalten. Nur bei sauberem Scan geht das
Repository öffentlich.

## Meldung

Dies ist ein Dokumentations-Repository ohne laufenden Code. Wer etwas findet, das nicht öffentlich
sein sollte, öffnet ein Issue oder kontaktiert den Maintainer.
