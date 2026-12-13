🌐 [English](governance.md) · [Deutsch](governance.de.md) · [Repo-Start](../README.de.md)

# Governance und menschliche Kontrolle

Ein Operations Center für autonome Agenten ist nur nützlich, wenn der Mensch wirklich eingreifen
kann und das System nicht still das Falsche tun kann. Agent HQ ist um diese Einschränkung herum
gebaut.

![Governance](diagrams/governance-gate.svg)

## Die vier Kontrollpunkte

1. **Standardmäßig lesend.** Die Bridge öffnet jeden Runtime-Store lesend. Ihre Schreibvorgänge sind
   eine kleine, explizite Menge, die ein Mensch auslöst: eine Aufgabe anlegen, den Status einer
   Aufgabe ändern (freigeben / archivieren), ein Brainstorming-Ergebnis schreiben und das eigene
   Gedächtnis des Büro-Chats. Ein kompromittiertes oder fehlerhaftes Frontend kann den Agentenzustand
   nicht umschreiben.
2. **Menschliches Freigabe-Gate.** Arbeit ist nicht "erledigt", bis ein Mensch es sagt. Das Büro
   kann erledigt *zeigen*; es kann erledigt nicht *erklären*. Das spiegelt das Fail-Closed-
   Release-Gate des weiteren Systems: Ist das Gate nicht erfüllt, erfolgt keine Freigabe.
3. **Keine Modell- oder Provider-Wechsel aus der Konsole.** Es gibt keinen Codepfad in Agent HQ,
   der Modell, Provider oder Rechte eines Agenten ändert. Das sind Betreiber-Änderungen, außerhalb
   der Konsole vorgenommen. Die Konsole beobachtet und bittet; sie rekonfiguriert nicht.
4. **Explizite Aktionen mit einem Zweck.** Jede Mutation ist eine einzelne, benannte, menschlich
   ausgelöste Aktion: Aufgabe anlegen, zuweisen bzw. delegieren, Folgeticket öffnen, Status ändern,
   Chat-Turn senden oder Brainstorming starten. Es gibt keinen "irgendwas ausführen"-Knopf.

## Fail-Closed, nicht Fail-Open

Das leitende Prinzip ist dasselbe wie im weiteren Agenten-Stack: **bei Zweifel stoppen.** Lässt
sich ein Store nicht lesen, zeigt das Büro keine Daten statt veralteter. Ist ein Gate nicht erfüllt,
kommt Arbeit nicht voran. Lässt sich die Szene nicht aufbauen, zeigt sie einen Fehler statt einer
leeren Lüge. Das System sieht lieber kaputt aus als gut, wenn es nicht gut ist.

## Transparenzpflichten (EU AI Act)

Das System ist mit Blick auf die Transparenzpflichten des EU AI Act entworfen:

- **Art. 50 (Transparenz):** KI-erzeugte oder KI-produzierte Ausgabe wird am Nutzungsort als solche
  offengelegt. Die Demo-Aufnahme und jedes veröffentlichte Artefakt stellen klar, dass die Agenten
  KI-Systeme sind.
- **Art. 12 (Aufzeichnung):** Die Runtime führt eine Ereignishistorie (Task-Events, Ausführungen),
  die die Konsole liest statt ersetzt. Die Konsole wird nicht zur Quelle der Wahrheit.
- **Art. 14 (menschliche Aufsicht):** Das menschliche Freigabe-Gate ist ein echter, erzwungener
  Schritt, kein Etikett.

Das sind Design-Ausrichtungen, keine Behauptung einer Zertifizierung. Die Policy-as-Code-Seite
steht in der breiteren Governance-Referenz.

## Datenschutz und Datenminimierung

- **Lokal zuerst.** Runtime, Stores und Büro laufen auf einer Maschine. Nichts geht an Dritte außer
  den Modellaufrufen, die ein Agent selbst macht.
- **Der Key verlässt nie den Server.** Der Modell-API-Key wird serverseitig aufgelöst und nie an den
  Browser gesendet.
- **Minimierung bei Veröffentlichung.** Das Büro kann Session-Text, Chat-Gedächtnis und Pfade
  anzeigen. Nichts davon wird veröffentlicht: Regeln und Pre-Publish-Scan stehen in
  [SECURITY.md](../SECURITY.de.md).

## Wie Aufsicht in der Praxis aussieht

Aufsicht in Agent HQ ist ein Blick, keine Untersuchung:

- Durch den Raum gehen und sehen, wer arbeitet, denkt, frei oder blockiert ist.
- Das Board lesen: was offen, blockiert oder beim Menschen wartend ist.
- Das Thought Board lesen: Hintergrund-Arbeit (Subagenten, Cron-Läufe, laufende Aufgaben).
- Einen Session-Monitor öffnen und genau sehen, was ein Agent gerade produziert.

Das Designziel: Der für die Flotte verantwortliche Mensch kann "ist irgendetwas falsch?" in
Sekunden beantworten, aus demselben Raum, in dem die Arbeit passiert.
