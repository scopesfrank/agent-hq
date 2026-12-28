🌐 [English](decisions.md) · [Deutsch](decisions.de.md) · [Repo-Start](../../README.de.md)

# Technische Herausforderungen und Architekturentscheidungen

Die interessante Ingenieursarbeit in Agent HQ ist nicht das 3D. Es ist, ein lebendes
Multi-Agenten-System beobachtbar zu machen, ohne darüber zu lügen. Das sind die Entscheidungen,
die getragen haben.

## ADR-1 - An echte Runtime-Profile binden, nicht an ein Mock

**Kontext.** Eine hübsche Demo ist leicht, wenn die Agenten Marionetten sind. Eine Marionette kann
aber nicht mit ihrem echten Modell antworten, und ihr "arbeitet"-Status bedeutet nichts.

**Entscheidung.** Jeder Agent im Büro bindet an ein echtes Runtime-Profil. Chat geht an das echte
Modell des Agenten; Aufgaben tragen das echte Assignee-Feld, das der Dispatcher nutzt.

**Konsequenz.** Das Büro ist nur so korrekt wie die Flotte. Genau das ist der Punkt. Ein im Raum
erteilten Auftrag ist ein echter Dispatch.

## ADR-2 - Zustand aus Buchhaltung ableiten, nie aus Selbstauskunft

**Kontext.** Das wichtigste Signal in einer Flotte ist die *Abwesenheit* von Aktivität. Ein
feststeckender Agent, der seinen Status selbst meldet, ist nutzlos, denn ein feststeckender Agent
meldet nichts.

**Entscheidung.** Jeder Büro-Zustand wird von der Bridge aus externen Runtime-Aufzeichnungen
(Turn-Leases, Delegationen, Task-Events) berechnet, nie vom Agenten gesetzt.

**Konsequenz.** Ein Agent kann "arbeitet" nicht fälschen: Der Status spiegelt *erkannte Aktivität*
(einen echten Lease), keine Selbstauskunft; ein feststeckender Agent, dessen Lease abläuft, zeigt
sich als frei. Auch die Grenze wird ehrlich benannt - ein noch gültiger Lease belegt Aktivität,
nicht zwingend sinnvollen Fortschritt; das Büro zeigt, dass ein Turn läuft, nicht dass er Wert
erzeugt.

## ADR-3 - Eine einzelne Node-Bridge ohne Abhängigkeiten

**Kontext.** Eine Überwachungsschicht, die eigenes Runtime-Risiko mitbringt (Abhängigkeitsbaum,
Build-Schritt, Versionsdrift), ist eine Bürde.

**Entscheidung.** Die Bridge ist ein Node-Prozess, der nur `node:http`, `node:fs`, `node:sqlite`
nutzt. Keine Fremdabhängigkeiten, kein Build-Schritt.

**Konsequenz.** Nichts zu installieren, nichts zu driften, nichts für CVEs. Sie läuft, solange Node
läuft. Der Preis ist etwas mehr handgeschriebener Code (783 Zeilen) statt eines Frameworks.

## ADR-4 - Polling statt Event-Bus

**Kontext.** Ein Push-Kanal (WebSocket) ist die "korrekte" Antwort für Echtzeit-Zustand, bringt aber
einen zweiten zustandsbehafteten Dienst und ein Reconnect-Problem in ein System, das Agenten-
Neustarts überleben muss.

**Entscheidung.** In einem Intervall pollen und in der Szene abgleichen.

**Konsequenz.** Einfacher, neustart-toleranter, kein zweiter Dienst. Der Preis ist Latenz (ein
Statuswechsel wird nach einem Poll sichtbar) und redundante Lesevorgänge. Das wird überdacht, wenn
die Flotte wächst oder das Poll-Intervall sichtbar stört. Ein Trade-off, kein endgültiges Urteil.

## ADR-5 - Lesende Bridge, einige explizite Schreibvorgänge

**Kontext.** Eine Konsole, die in den Agentenzustand schreiben kann, kann den Agentenzustand
beschädigen.

**Entscheidung.** Die Bridge öffnet jeden Runtime-Store lesend. Ihre Schreibvorgänge sind eine
kleine, explizite Menge, die ein Mensch auslöst: eine neue Aufgabe, eine Statusänderung, eine
Brainstorming-Ergebnisdatei und das eigene Gedächtnis des Büro-Chats.

**Konsequenz.** Ein Bug im Frontend kann den Agentenzustand der Flotte nicht beschädigen. Der
Wirkungsradius des beobachtenden Systems ist eine Handvoll wohldefinierter Operationen.

## ADR-6 - Frontend-Assets eingebunden, kein CDN

**Kontext.** Ein CDN-Aufruf zur Laufzeit ist eine Abhängigkeit von Dritten, ein
Verfügbarkeitsrisiko und ein Datenschutz-Leck.

**Entscheidung.** Three.js und seine Addons sind ins Produkt eingebunden und werden lokal
ausgeliefert.

**Konsequenz.** Das Büro läuft offline und leakt nichts an ein CDN. Der Preis ist ein größeres
Produkt-Repository und manuelle Updates der eingebundenen Bibliothek.

## ADR-7 - Ein globales Board, als eine Sicht gelesen

**Kontext.** Arbeit lag früher auf einem globalen Board plus Boards pro Projekt. Eine Sicht, die nur
eines zeigte, verbarg echte Arbeit; eine Sicht, die alles zusammenführte, war die erste Antwort.

**Entscheidung.** Das System wurde auf **ein einziges globales Board** konsolidiert (13.12.2026):
die Projekt-Boards wurden entfernt, jede Aufgabe liegt jetzt in einer `kanban.db`. Die Board-Sicht
führt weiterhin alle gefundenen Board-Dateien zusammen, taggt jede Karte mit ihrem Board-Namen und
sortiert je Spalte neueste zuerst, sodass derselbe Code skaliert, falls wieder mehr Boards
entstehen.

**Konsequenz.** Der Mensch sieht alle offene Arbeit an einem Ort, mit einem einfacheren und
billigeren Lesezugriff (eine SQLite-Datei in dieser Größe). Der Merge-Pfad bleibt eine Fähigkeit,
keine Abhängigkeit.

## Die schwierige Stelle, benannt

Wenn eine Sache hier mitnehmenswert ist, dann ADR-2. Der Rest ist Engineering-Geschmack. ADR-2 ist
die Erkenntnis, dass **ein Operations Center das System beobachten muss, wie ein Auditor es täte,
nicht wie das System gesehen werden möchte** - aus Aufzeichnungen, die das beobachtete System nicht
schreiben kann.
