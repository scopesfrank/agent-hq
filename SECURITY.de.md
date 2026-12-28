🌐 [English](SECURITY.md) · [Deutsch](SECURITY.de.md)

# Sicherheit und Redaktionsrichtlinie

Agent HQ wird als **sanitisierte technische Fallstudie** veröffentlicht. Der Produktiv-Quellcode
bleibt privat. Diese Seite benennt genau, was ausgeschlossen ist und wie die veröffentlichten
Artefakte geprüft werden.

## Zwei Kategorien veröffentlichter Inhalte

Dieses Repository veröffentlicht zwei klar getrennte Arten von Inhalten:

1. **Aggregate** (die Betriebskennzahlen): nur Zählungen und Statusverteilungen - keine
   Aufgabentitel, -texte, Session-Texte, Pfade oder IDs. Siehe [operations-metrics.de.md](docs/operations-metrics.de.md).
2. **Freigegebene Demo-Inhalte** (die Demo-Aufnahme und die Screenshots): einzeln gegen die
   Redaktionsrichtlinie unten geprüft. Sie dürfen Agenten-Identität und -Status sowie eigene,
   geprüfte Aufgabentitel des Betreibers zeigen.

## Was bewusst nicht in diesem Repository ist

- **Produktiv-Quellcode.** Die Node-Bridge, die Three.js-Szene, die Minigames und die Agenten-
  Konfiguration werden nicht veröffentlicht. Dieses Repository enthält Dokumentation, Diagramme,
  sanitisierte Assets, den CI-Workflow und Validator (`.github/workflows/docs-ci.yml`,
  `scripts/validate.py`), die Beispiel-Aggregate (`examples/operations-metrics.json`) und das
  Changelog.
- **Secrets.** Keine API-Keys, Tokens, `.env`-Dateien oder Credentials irgendeiner Art. Der
  Modell-Key wird im Produkt serverseitig aufgelöst und wechselt nie in den Browser. Ein
  gitleaks-Secret-Scan läuft bei Pushes auf main und Pull Requests gegen main (`.github/workflows/docs-ci.yml`).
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

1. Jede Tafel, jeder Monitor und jedes Overlay, das **persönliche Notizen, Daten Dritter, lokale
   Dateipfade, Zugangsdaten, Session-Inhalte oder Kanal-/Session-IDs** zeigt, wird unkenntlich
   gemacht (verdeckt oder verwischt); diese Kategorien werden nie veröffentlicht.
2. Flächen mit **Agenten-Identität und -Status** (Name, Rolle, Badge, Position) werden unbearbeitet
   gezeigt; eigene Aufgabentitel des Betreibers nur nach Prüfung.
3. Die Aufnahme wird Bild für Bild gegen diese Richtlinie geprüft, bevor sie veröffentlicht wird.

Die aktuelle Aufnahme und die Screenshots wurden gegen diese Richtlinie geprüft und vom Betreiber
freigegeben (13.12.2026). Das beschreibt den Prüfprozess; die Prüfprotokolle selbst sind nicht Teil
dieses Snapshots. Sie zeigen ausschließlich das eigene System des Betreibers - keine persönlichen
Notizen, Daten Dritter, Dateipfade, Zugangsdaten oder Session-Inhalte.

Die Screenshots in `assets/` werden nach denselben Regeln geprüft.

## Pre-Publish-Scan

Drei Prüfungen laufen automatisch in der CI bei Pushes auf main und Pull Requests gegen main
(`.github/workflows/docs-ci.yml`):

- **Struktur und Publikationsregeln.** `scripts/validate.py` prüft, dass jede SVG wohlgeformtes
  XML ist, jede JSON parst und jeder lokale Link und jedes `<img src>` im Markdown auf eine
  existierende Datei zeigt. Derselbe Lauf setzt die automatisierten Publikationsregeln dieser
  Seite durch: keine absoluten Pfade (Home-Verzeichnis- und Laufwerkspfade), keine verbotenen
  Dateitypen (`*.mp4` außer der geprüften Demo, `*.db`, `*.wav`, `*.safetensors`, `*.glb`) und
  keine Em-Dashes in Markdown-Dokumenten (Hausstil nutzt "-"). Seine eigenen Tests laufen im
  selben Job (`python -m unittest discover -s scripts -p "test_*.py"`).
- **Kennzahlen-Konsistenz.** `scripts/check_metrics.py` vergleicht jede Kennzahlen-Zeile in
  `docs/operations-metrics.md`, `docs/operations-metrics.de.md`, `README.md` und `README.de.md`
  mit `examples/operations-metrics.json`.
- **Secrets.** gitleaks scannt die Historie auf API-Keys, Tokens und private Schlüssel.

Zusätzlich wird vor jedem öffentlichen Push eine manuelle Checkliste (lesend) abgearbeitet. Diese
Punkte bleiben manuell, weil sie menschliche Bewertung brauchen:

- Kanal- und Session-ID-Muster,
- inhaltliche Prüfung: keine Aufgabentexte, Session-Inhalte, Modell-Prompts oder -Ausgaben,
  persönliche Notizen oder Daten Dritter in Prosa, Screenshots oder der Demo-Aufnahme,
- die Prüfung der Demo-Aufnahme Bild für Bild (siehe oben).

`git ls-files` wird geprüft, um nur erwartete Typen zu enthalten. Die manuelle Checkliste ist ein
Prozess; aus diesem Snapshot reproduzierbar sind nur ihre automatisierten Teile. Nur bei sauberem
Scan geht das Repository öffentlich.

## Meldung

Dies ist ein Dokumentations-Repository ohne laufenden Code. Wer etwas findet, das nicht öffentlich
sein sollte, öffnet ein Issue oder kontaktiert den Maintainer.
