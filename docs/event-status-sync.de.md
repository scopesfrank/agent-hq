🌐 [English](event-status-sync.md) · [Deutsch](event-status-sync.de.md) · [Repo-Start](../README.de.md)

# Ereignis- und Statussynchronisation

Wie der Zustand einer laufenden Flotte in eine Browser-Szene kommt, die keinen Push-Kanal hat,
und wie er dabei ehrlich bleibt.

![Datenfluss](diagrams/data-flow.svg)

## Das Problem

Eine Multi-Agenten-Flotte ist ein verteiltes System mit einer sehr unbequemen Eigenschaft: Das
wichtigste Signal ist die *Abwesenheit von Aktivität*. Ein feststeckender Agent sieht genau aus
wie ein nachdenkender Agent, wenn man nicht an der richtigen Stelle nachsieht. Ein naives Dashboard
lässt Agenten ihren Status selbst melden; genau das ist das Signal, dem man nicht trauen kann,
denn ein feststeckender Agent meldet nichts, oder schlimmer: "alles gut".

Agent HQ löst das, indem es den Agenten nicht fragt. Es leitet jeden Zustand aus einer externen,
schwer fälschbaren Aufzeichnung ab: der Buchhaltung der Runtime selbst.

## Zustand wird abgeleitet, nicht gemeldet

| Büro-Zustand | Abgeleitet aus | Ehrlich, weil |
|---|---|---|
| **arbeitet** (sitzt, tippt, Monitor glüht) | aktiver Turn-Lease für das Profil | ein Lease existiert nur, während ein Turn wirklich läuft |
| **denkt nach** (Punkte über dem Kopf) | laufender Turn noch ohne Lease | spiegelt das Modell-Aufruffenster |
| **spricht** (grün) | aktiver Chat-Turn aus dem Büro | an eine echte Anfrage gebunden |
| **frei** (grau) | kein Lease, kein ausstehender Turn | der Standard, wenn nichts zutrifft |
| **spielt / surft** | eine Büro-Aktivität eines freien Agenten | eigene Wahl eines freien Agenten, klar Nicht-Arbeit |
| **Hintergrund-Aufgaben** | Async-Delegationen, Cron-Läufe, Hintergrund-Terminals, laufende Board-Tasks | vier unabhängige Runtime-Aufzeichnungen |

Die Schlüsseleigenschaft: Ein Agent kann sein eigenes Badge nicht setzen. Das Badge wird von der
Bridge aus Aufzeichnungen berechnet, die der Agent nicht kontrolliert, spiegelt also *erkannte
Aktivität*. Die ehrliche Grenze: Ein gültiger Lease heißt, dass ein Turn läuft, nicht dass
Fortschritt entsteht - ein Turn kann einen Lease halten und trotzdem wenig produzieren. Steht ein
Agent still und läuft sein Lease ab, zeigt das Büro ihn als frei, nicht als arbeitend.

## Die Synchronisationsschleife

Es gibt kein WebSocket und keinen Server-Push. Die Szene pollt die Bridge in einem Intervall und
gleicht ab:

1. Das Frontend fragt `/api/status`, `/api/thoughts`, `/api/kanban` und `/api/crons` auf einem
   Timer ab.
2. Die Bridge öffnet jeden Store lesend, führt eine kleine Abfrage aus und liefert ein kompaktes
   JSON-Payload.
3. Die Szene diff't das Payload gegen das aktuell Gerenderte und animiert nur die Änderungen
   (ein Badge-Wechsel, ein Gang zum Schreibtisch, eine neue Karte).

Das ist eine bewusste Einfachheits-Entscheidung. Warum Polling hier gewann und was den Wechsel zu
einem Event-Bus auslösen würde, steht in [ADR-4](adr/decisions.de.md).

## Frische und Ausfall

Die Takte und das Sichtbarkeitsfenster unten beschreiben das laufende System; der Laufzeit-Code,
der sie umsetzt, ist nicht Teil dieses Snapshots.

- **Frische ist sichtbar.** Das Whiteboard (Crons + Flotte) aktualisiert im 30-s-Takt; Status und
  Gedanken pollen schneller. Veraltete Daten werden nie als live gezeigt: Die Szene zeigt nur, was
  der letzte Poll zurückgab.
- **Ein toter Store ist eine sichtbare Lücke, kein Absturz.** Jeder Lesevorgang ist abgesichert;
  eine fehlende oder gesperrte Datenbank liefert "keine Daten" für diese Fläche statt einer
  kaputten Szene. Die Bridge öffnet jeden Store mit Timeout, damit ein gesperrter Schreiber die
  API nicht aufhängt.
- **Fertige Arbeit bleibt kurz sichtbar.** Abgeschlossene Hintergrund-Aufgaben bleiben etwa drei
  Minuten sichtbar, damit ein Mensch an der Konsole sieht, wie Arbeit *fertig wird*, statt einfach
  auszublinken.

## Warum die letzten Session-Zeilen zählen

Arbeitet ein Agent, zeigt sein Monitor die **letzten ~20 Zeilen seiner echten Session**. Diese
Anzeigegrenze beschreibt das laufende System; der Laufzeit-Code ist nicht Teil dieses Snapshots. Das
ist die überzeugendste Fläche im Büro: kein Statuswort, sondern die tatsächliche Ausgabe des Agenten,
gelesen aus genau dem Session-Record, den die Runtime nutzt. Es ist zugleich die Fläche, die vor
einer Veröffentlichung am sorgfältigsten unkenntlich gemacht wird (siehe
[SECURITY.md](../SECURITY.de.md)), weil sie aufgabenspezifischen Text enthalten kann.
