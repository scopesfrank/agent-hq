🌐 [English](architecture.md) · [Deutsch](architecture.de.md) · [Repo-Start](../README.de.md)

# Systemarchitektur

Agent HQ ist ein Drei-Schichten-System. Die Schichten sind bewusst dünn und die Grenzen
bewusst strikt: Die Präsentationsschicht darf fast alles lesen und fast nichts schreiben.

![Architektur](diagrams/architecture.svg)

## Schicht 1 - Runtime (besitzt die Wahrheit)

Die Runtime ist die Agenten-Flotte selbst. Sie gehört nicht zu diesem Projekt; sie ist das
System, das Agent HQ beobachtet. Ihr Zustand liegt in lokalen Stores:

| Store | Inhalt |
|---|---|
| `state.db` (eine pro Profil) | Sessions, Nachrichten, Turn-Leases, Async-Delegationen |
| `kanban.db` (ein einziges globales Board) | Aufgaben, Task-Runs, Task-Events, Kommentare |
| `cron/jobs.json` | geplante Jobs, ihre Zeitpläne und Prompts |
| `cron/executions.db` | Ausführungshistorie und Incidents |
| `processes.json` | Hintergrund-Terminals |
| `data/office-memory.json` | das eigene Kurzzeitgedächtnis des Büro-Chats (vom Bridge geschrieben) |

Die Runtime ist die einzige Quelle der Wahrheit. Agent HQ erfindet keinen Zustand; sagt ein
Store nichts, zeigt die Szene nichts.

## Schicht 2 - Bridge (eine dünne, überwiegend lesende API)

Die Bridge ist ein einzelner Node-Prozess mit **null Fremdabhängigkeiten** (`node:http`,
`node:fs`, `node:sqlite`). Sie liefert das statische Frontend aus und stellt eine kleine
HTTP-API bereit:

| Endpunkt | Methode | Liest / schreibt |
|---|---|---|
| `/api/bots` | GET | die Flotte, live aus den Profilkonfigurationen gelesen (Name, Rolle, Modell, Persona) |
| `/api/status` | GET | echte Agentenaktivität aus Turn-Leases in `state.db` |
| `/api/chat` | POST | proxy't einen Chat-Turn zum Modell des Agenten (Key bleibt serverseitig) |
| `/api/crons` | GET | geplante Jobs und ihr nächster Lauf |
| `/api/kanban` | GET / POST | liest das aggregierte Board; legt eine neue Aufgabe an |
| `/api/kanban/move` | POST | ändert den Status einer Aufgabe (freigeben / archivieren) |
| `/api/thoughts` | GET | Gedanken je Agent und die letzten Session-Zeilen (dargestellt auf dem Thought Board) |
| `/api/briefing` | GET | offene/blockierte Aufgaben plus die nächsten drei Cron-Läufe |
| `/api/brainstorm` | POST | verteilt ein Thema an die Flotte, schreibt das Ergebnis auf Platte |
| `/api/office-memory` | GET | das persistierte Gedächtnis des Büro-Chats |
| `/api/health` | GET | Liveness für die Boot-Sequenz des Frontends |

Zwei Designregeln halten die Bridge zusammen:

1. **Standardmäßig lesend.** Jeder Runtime-Store wird über `{ readOnly: true }`-Verbindungen gelesen; die wenigen Schreibvorgänge, die ein Mensch explizit auslöst, laufen über einen eigenen Schreibpfad. Die
   Schreibvorgänge der Bridge sind eine kleine Menge, die ein Mensch explizit auslöst: eine Aufgabe
   anlegen (`POST /api/kanban`), den Status einer Aufgabe ändern (`POST /api/kanban/move`), ein
   Brainstorming starten (`POST /api/brainstorm`, Ergebnis auf Platte) und die eigene
   Gedächtnisdatei des Büro-Chats.
2. **Kein Secret über die Grenze.** Der Modell-API-Key wird serverseitig aufgelöst (aus der
   Umgebung oder einem Profil-`.env`) und verlässt den Prozess nie. Der Browser sieht ihn nie.

## Schicht 3 - Präsentation (Three.js im Browser)

Das Frontend ist eine Three.js-Szene (gerendert mit Bloom und Umgebungslicht) plus die
Spiel- und Board-Overlays. Sie pollt die Bridge in einem Intervall und gleicht das Gerenderte
gegen die API-Antworten ab. Nichts in der Präsentationsschicht ist eine Zustandsquelle; sie ist
eine Projektion.

Zentrale Eigenschaften (der Produktcode und die Assets, die sie umsetzen, sind nicht Teil dieses
Snapshots):

- **Nur lokale Assets.** Three.js und seine Addons sind ins Produkt eingebunden; zur Laufzeit
  gibt es keinen CDN-Aufruf. Die Möbel werden aus 10 GLB-Modellen geladen, die mit dem Produkt
  ausgeliefert werden (in Blender erstellt); prozedurale Geometrie ist nur der Fallback, falls ein
  Modell fehlt.
- **Deterministischer Start mit sichtbarem Fehler.** Scheitert der Szenenaufbau, zeigt die UI ein
  Fehler-Overlay statt eines endlosen "wird aufgebaut"-Zustands.
- **Flüssig, aber begrenzt.** Bewegung ist WASD plus Maus-Look mit 21 Kollisionsboxen; ein Agent,
  der 2,5 s nicht vorankommt, gibt sein Ziel auf statt endlos zu laufen.

## Warum drei Schichten

Die Trennung existiert, damit das *beobachtete* System und das *beobachtende* System sich nicht
gegenseitig beschädigen können. Die Flotte kann neu gestartet, umkonfiguriert oder beschädigt
werden, ohne die Konsole anzufassen; die Konsole kann neu geladen oder ersetzt werden, ohne die
Flotte anzufassen. Die einzige Kopplung ist der Lesevertrag der Bridge. Das macht die Kennzahlen
in [operations-metrics.de.md](operations-metrics.de.md) vertrauenswürdig: Sie werden aus der
Runtime gelesen, nicht von der Konsole gemeldet.

## Datenfluss in einer Zeile

`state.db / kanban.db / jobs.json  ->  Bridge (lesendes SQL + JSON)  ->  HTTP-API  ->  Three.js-Szene`

Die Gegenrichtung sind einige explizite Pfeile: `menschliche Aktion -> POST /api/kanban (anlegen) /
/api/kanban/move (Status) / POST /api/brainstorm -> die Runtime`.
