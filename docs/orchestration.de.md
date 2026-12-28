🌐 [English](orchestration.md) · [Deutsch](orchestration.de.md) · [Repo-Start](../README.de.md)

# Aufgabenverteilung und Orchestrierung

Wie aus einer Aufgabe Arbeit wird und wie der Mensch im Kreis bleibt. Das Büro ist die
Eingangsfläche; die Runtime übernimmt das Verteilen.

![Orchestrierung](diagrams/orchestration.svg)

## Der Aufgaben-Lebenszyklus

Aufgaben liegen auf einem einzigen globalen Board. Eine Aufgabe hat Titel, Zuständigen, Status und
eine Ereignishistorie. Die im Büro gerenderten Status sind die echten Dispatcher-Status:

`triage -> to do -> ready -> running (läuft) -> blocked (blockiert) / review -> done (erledigt) -> archived (archiviert)`

Über das laufende System am Tag der Fallstudie: **64 Aufgaben, 136 Task-Runs, 18.104 Task-Events,
131 Kommentare**, auf **1 Board**, mit **8 verschiedenen Zuständigen**.

## Der Sechs-Schritt-Ablauf, den das Büro abbildet

Das ist das Betriebsmodell, um das das Büro gebaut ist. (Die veröffentlichte Aufnahme zeigt das
Büro im eingebauten Simulationsmodus, also die Flächen statt eines Live-Laufs.)

1. **Ein Mensch erteilt eine Aufgabe.** Frank tippt sie ins Büro ein, oder klickt einen
   Schreibtisch und nutzt "Auftrag an &lt;Bot&gt;". Beides wird eine echte Aufgabe.
2. **Der Orchestrator verteilt sie.** Die Aufgabe wird mit einem `assignee` (dem Profil des Agenten)
   geschrieben. Der Dispatcher nimmt sie für dieses Profil auf.
3. **Die Agenten wechseln ihren Status.** Der Lease des zugewiesenen Agenten wird aktiv; im Büro
   setzt er sich hin und sein Badge springt auf *arbeitet*; sein Monitor zeigt seine Session.
   Andere Agenten bleiben frei oder nehmen ihre eigene Hintergrund-Arbeit auf.
4. **Ein Agent prüft das Ergebnis.** Ein Review-Schritt (ein Reviewer-Profil oder ein eigener
   Review-Status) prüft die Ausgabe gegen die Aufgabe.
5. **Ein Mensch gibt frei.** Die Aufgabe durchläuft ein menschliches Freigabe-Gate, bevor das
   Ergebnis als erledigt gilt.
6. **Das fertige Ergebnis wird präsentiert.** Die Aufgabe landet in *erledigt*; das Büro
   spiegelt das.

Im Produktivbetrieb werden die Schritte 2 bis 4 nicht über einem Mock erzählt: Sie sind als echte
Statuswechsel sichtbar, von der Runtime getrieben, und Schritt 5 ist ein echtes Gate.

## Wie eine Aufgabe aus dem Büro entsteht

Drei Einstiegspunkte, alle schreiben echte Aufgaben:

- **Direkte Aufgabe.** Das Eingabefeld des Boards legt per `POST /api/kanban` eine Aufgabe auf dem
  globalen Board an, optional mit Zuständigem.
- **Auftrag an einen Agenten.** Ein Klick auf einen Agenten (oder seinen Stuhl) öffnet ein
  "Auftrag an &lt;Bot&gt;"-Overlay; Bestätigen legt eine Aufgabe mit `assignee = agent.profile` und
  Status `ready` an.
- **Ticket aus einer Karte.** Ein Klick auf eine bestehende Karte öffnet eine Detailansicht, deren
  Button "Ticket an Zuständigen" eine Folgeaufgabe für denselben Zuständigen anlegt.

Ein Klick löst die Aktion aus; ein Ziehen dreht die Kamera. Beides stört sich nicht.

## Dispatch, Review und das menschliche Gate

- **Dispatch** ist Sache der Runtime. Das Büro schreibt nur die Aufgabe; es führt keine Agenten aus.
- **Review** ist ein erstklassiger Schritt: Arbeit kann in einen Review-Status wandern oder an ein
  Reviewer-Profil übergeben werden, damit ein Ergebnis geprüft wird, bevor es akzeptiert wird.
- **Das menschliche Freigabe-Gate** ist der letzte Schritt. Nichts im Büro markiert Arbeit von
  selbst als erledigt; eine menschliche Entscheidung schließt den Kreis. Das ist dieselbe
  Fail-Closed-Philosophie wie in [governance.de.md](governance.de.md).

## Geplante Automatisierung

Nicht alle Arbeit wird von einem Menschen ausgelöst. **12 geplante Jobs** laufen nach eigenen
Zeitplänen (**402 Ausführungen** erfasst, davon **363 abgeschlossen**). Das Büro zeigt sie auf dem
Whiteboard und im Tagesbriefing (offene/blockierte Aufgaben plus die nächsten drei Läufe), sodass
geplante Arbeit neben menschlich ausgelöster sichtbar ist statt in einem Log verborgen.

## Was das Büro bewusst *nicht* tut

- Es startet keine Agenten, beendet keine Agenten und ändert weder Modell noch Rechte.
- Es markiert keine Aufgaben von selbst als erledigt; nur eine menschliche Entscheidung tut das.
- Es erfindet keine Aufgaben, um beschäftigt auszusehen; das Board zeigt die echte Queue, leer oder
  nicht.
