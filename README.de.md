🌐 [English](README.md) · [Deutsch](README.de.md)

# Agent HQ - Interaktives 3D-Operations-Center für autonome KI-Agenten

Eine räumliche Oberfläche zum Überwachen, Koordinieren und Steuern eines Multi-Agenten-KI-
Ökosystems: Echtzeit-Agentenstatus, Aufgaben-Orchestrierung, geplante Automatisierung und
menschliche Aufsicht in einem Bild.

[![agent-hq docs](https://github.com/scopesfrank/agent-hq/actions/workflows/docs-ci.yml/badge.svg)](https://github.com/scopesfrank/agent-hq/actions/workflows/docs-ci.yml)

> **Dies ist eine technische Fallstudie, nicht der Produktiv-Quellcode.** Der produktive Code
> (der Node-Server, die Three.js-Szene, die Agenten-Konfiguration) bleibt privat. Dieses
> Repository dokumentiert Architektur, Datenfluss und Betriebsmodell und belegt jede Zahl mit
> einer echten Quelle. Was bewusst ausgeschlossen ist, steht in [SECURITY.de.md](SECURITY.de.md).

## Highlights

- **Im Produktivbetrieb eine Live-Ansicht, kein Mock.** Die Szene rendert den Zustand einer echten,
  laufenden Multi-Agenten-Flotte - Sessions, Aufgaben-Board, geplante Jobs - nur lesend aus der Runtime.
- **Räumliche Aufsicht.** Ein 3D-Büro im Browser: durch den Raum laufen, jeder Agent an seinem
  Schreibtisch, sein Monitor zeigt die letzten Zeilen seiner echten Session.
- **Ehrlicher Zustand, mit Grenzen.** Jeder Agentenstatus wird aus Buchhaltung abgeleitet, die die
  Agenten nicht schreiben können - das Büro zeigt *erkannte Aktivität* (einen gültigen Lease), keine
  Selbstauskunft. Ein gültiger Lease belegt Aktivität, nicht zwingend sinnvollen Fortschritt
  ([ADR-2](docs/adr/decisions.de.md)).
- **Read-mostly by Design.** Die Bridge liest jeden Store über `{ readOnly: true }`-Verbindungen;
  die wenigen Schreibvorgänge, die ein Mensch explizit auslöst, laufen über einen eigenen
  Schreibpfad ([ADR-5](docs/adr/decisions.de.md)).

## Demo

Die folgende Aufnahme zeigt einen interaktiven Rundgang durch Agent HQ im integrierten
**Simulationsmodus**. Im produktiven Betrieb wird dieselbe Oberfläche mit den tatsächlichen
Zuständen der Hermes-Agentenflotte synchronisiert.

![Agent HQ Demo](assets/agent-hq-demo.gif)

▶ **[Vollständige Aufnahme - MP4, ca. 57 s, ~6 MB](assets/agent-hq-demo.mp4)**. Das GIF oben ist
eine kurze Inline-Vorschau; das MP4 ist die vollständige Bildschirmaufnahme. Tafeln, die
persönliche Notizen, lokale Dateipfade oder interne Prozessbefehle zeigen würden, werden vor der
Veröffentlichung geprüft.

## Die Idee in einer Minute

Agent HQ macht eine Flotte autonomer KI-Agenten zu etwas, das man *sehen* und *durchlaufen*
kann. Jeder Agent ist eine Figur in einem browserbasierten 3D-Büro. Man bewegt sich mit WASD
durch den Raum, geht an einen Schreibtisch und spricht mit einem Agenten; der Agent antwortet
mit seinem echten Modell. Die Szene ist keine Animation über einem Mock: Jeder sichtbare
Zustand wird aus der laufenden Agenten-Runtime gelesen.

- Ein Agent, der **arbeitet**, sitzt an seinem Schreibtisch und tippt; sein Monitor zeigt die
  letzten Zeilen seiner echten Session.
- Ein Agent, der **nachdenkt**, hat eine Reihe Punkte über dem Kopf.
- Das **Kanban-Board** an der Wand ist das echte Aufgaben-Board; neue Karten, die man eintippt,
  landen in der echten Dispatcher-Queue.
- Das **Thought Board** zeigt, was die Flotte gerade und im Hintergrund tut (Subagenten,
  Cron-Läufe, Hintergrund-Terminals, laufende Aufgaben).
- Ein **Server-Rack** blinkt schneller, wenn ein Agent wirklich arbeitet.

Der Sinn des Projekts ist derselbe wie der eines Operations Centers: ein verteiltes, weitgehend
autonomes System für den verantwortlichen Menschen lesbar machen, sodass Aufsicht ein Blick ist
und keine Untersuchung.

## Was diese Fallstudie abdeckt

| Abschnitt | Was gezeigt wird |
|---|---|
| [Architektur](docs/architecture.de.md) | Zero-Dependency-Node-Backend, Browser-Frontend, die gelesenen Datenquellen |
| [Agenten-Anbindung](docs/agent-integration.de.md) | Wie die Flotte verdrahtet ist: Profile, Modelle, Personas, Routing |
| [Ereignis- & Statussynchronisation](docs/event-status-sync.de.md) | Wie der Agentenstatus ohne Push-Kanal in die Szene kommt |
| [Orchestrierung](docs/orchestration.de.md) | Aufgaben-Eingang, Dispatch, Review und das menschliche Freigabe-Gate |
| [Governance & menschliche Kontrolle](docs/governance.de.md) | Fail-Closed-Gates, das Freigabe-Gate, EU AI Act und Datenschutz |
| [Herausforderungen & Entscheidungen](docs/adr/decisions.de.md) | Die schwierigen Stellen und die Architekturentscheidungen dahinter |
| [Betriebskennzahlen](docs/operations-metrics.de.md) | Anonymisierte, aggregierte Zahlen aus dem Live-Betrieb des Autors |

## Architektur auf einen Blick

![Architektur](docs/diagrams/architecture.svg)

Das System hat drei Schichten. Eine **Runtime**-Schicht (die Agenten-Flotte: Profile, Sessions,
geplante Jobs, Aufgaben-Boards) besitzt die Wahrheit. Eine **Bridge**-Schicht (ein einzelner
Node-Prozess ohne Abhängigkeiten) liest diese Wahrheit nur lesend und stellt sie über eine
kleine HTTP-API bereit. Eine **Präsentations**-Schicht (Three.js im Browser) pollt die API und
rendert sie. Es gibt keinen Schreibpfad von der Szene in die Runtime, außer über dieselben Gates,
die auch ein Mensch benutzt: Aufgabe anlegen, zuweisen bzw. delegieren, Status ändern oder ein
Brainstorming starten.

## Gemessener Umfang

Alle Zahlen unten sind Aggregate aus dem Live-Betrieb der Flotte des Autors am Tag der Fallstudie
und anonymisiert. Die zugrunde liegenden Datenbanken und Laufprotokolle sind nicht Teil dieses
Snapshots, daher lassen sich die Aggregate hier nicht neu herleiten. Die Methode steht in
[Betriebskennzahlen](docs/operations-metrics.de.md); der vollständige Satz steht zusätzlich als
maschinenlesbares Aggregat in
[examples/operations-metrics.json](examples/operations-metrics.json).

| Kennzahl | Wert |
|---|---|
| Agenten in der Flotte (mit Schreibtisch) | 10 |
| Agenten-Profile mit eigenem Runtime-Zustand | 10 |
| Aggregierte Aufgaben-Boards | 1 |
| Erfasste Aufgaben | 64 |
| Aufgaben-Läufe | 136 |
| Aufgaben-Ereignisse | 18.104 |
| Erfasste Agenten-Sessions | 1.407 |
| Ausgetauschte Nachrichten | 129.092 |
| Geplante Jobs | 12 |
| Geplante Ausführungen | 402 |
| Eigenentwickelte Codezeilen | 5.993 |

## Grenzen und offene Arbeit

- **Einzelplatz-Anwendung by design.** Der aktuelle Stand ist eine Ein-Personen-Konsole: keine
  Mehrbenutzer-Konten, kein WebSocket-Fanout. Ein funktionierendes Operations Center für einen
  Betreiber, kein mandantenfähiges Produkt.
- **Polling statt Streaming.** Der Zustand wird in einem Intervall geholt; es gibt keinen Event-
  Bus. Das ist ein bewusster Trade-off (siehe [ADR-4](docs/adr/decisions.de.md)), keine
  abgeschlossene Entscheidung.
- **Stimmen pro Agent zurückgestellt.** Text-to-Speech pro Agent braucht die passende lokale
  Audio-Hardware und Stimmen; es ist ein Stub (Platzhalter), nicht ausgeliefert.
- **Eine begrenzte Steuerfläche, keine vollständige Steuerzentrale.** Die Szene führt nur eine kleine
  Menge von Aktionen aus, jede explizit von einem Menschen ausgelöst: Aufgabe anlegen, zuweisen bzw.
  delegieren, ein Folgeticket öffnen, den Status einer Aufgabe ändern (freigeben / archivieren), einen
  Chat-Turn an einen Agenten senden oder ein Brainstorming starten. Sie ändert nie das Modell, den
  Provider oder die Rechte eines Agenten und markiert nie Arbeit von selbst als erledigt.

## Zahlen nachvollziehen

Die Kennzahlen sind lesende Aggregate über lokale SQLite-Stores und die Job-Datei. Methode und
exakte Abfragen stehen in [docs/operations-metrics.de.md](docs/operations-metrics.de.md), damit
sie auf jeder Maschine, die die Flotte betreibt, neu hergeleitet werden können.

## Lizenz

MIT - siehe [LICENSE](LICENSE).
