🌐 [English](agent-integration.md) · [Deutsch](agent-integration.de.md) · [Repo-Start](../README.de.md)

# Agenten-Anbindung

Wie aus einer Flotte unabhängiger Agenten eine einzige Szene wird. Jeder Agent ist ein echtes,
separat konfiguriertes Runtime-Profil; das Büro ist eine Sicht auf diese Flotte, kein Wrapper um
ein einzelnes Modell.

## Die Flotte

Das Büro besitzt keine eigene Flottenliste, sondern liest die Flotte aus der Agent-Runtime selbst:
Jedes Profil unter `$HERMES_HOME/profiles/` (plus das Default-Profil) ist ein Agent. Der
Anzeigename kommt aus der `profile.yaml` des Profils (`ui_meta.hermes-bots.title`), das Modell aus
`model.default` seiner `config.yaml`; die Profilfarbe gilt, solange das Overlay keine setzt. Ein
kleines Overlay (`bots.json`) liefert nur Darstellung (Rollenlabel, Farbe, Akzent,
Schreibtischindex, Persona-Fallback sowie Name-/Modell-Fallback, wenn ein Profil nichts trägt) - ein
Modell des Profils kann es nicht überschreiben. Die Liste wird alle 60 s neu geladen - ein neues
Profil erscheint ohne Serverneustart; nur zwei Altprofile (`unixnerd`, `windows-nerd`) werden
übersprungen.

| Agent | Rolle | Modellfamilie | Profil |
|---|---|---|---|
| Oktopus | Routing & Koordination | DeepSeek Flash | default |
| Ask GPT | Zweitmeinung & Red-Team | GPT-Klasse | gpt |
| Author | Skript-Autorenschaft & Video | GPT-Klasse | frankscopes |
| Compliance | Prüfung & Regeln | DeepSeek Flash | compliance-nerd |
| Blender Pro | 3D & Blender | DeepSeek Flash | blender-nerd |
| Debuggy (GLM) | Debug & Analyse | GLM Flash | debuggy |
| Senior Fullstack | Entwicklung | DeepSeek Flash | seniorfullstack |
| Ui/Ux Pro | Design & UX | DeepSeek Flash | ui-ux-genius |
| Reviewer | Lektorat & Review | DeepSeek Flash | reviewer |
| Previewer | Vorabprüfung aller Inhalte | DeepSeek Flash | previewer |

Im Büro stehen Stand 2026-12-25 zehn Agenten, jeder mit eigenem Schreibtisch. Die
Kennzahlen-Aufnahme vom 2026-12-13 zählt ebenfalls zehn Profile: damals war das Profil für
WhatsApp-Anrufe noch dabei, das danach aus der Flotte entfernt wurde; `previewer` kam am 25.12.2026
hinzu. Die Namen oben sind die vom Betreiber vergebenen Anzeigenamen; das Büro bildet jeden auf ein
echtes Runtime-Profil ab.

![Agenten an ihren Schreibtischen](../assets/hq-agents.png)

## Was "Anbindung" hier bedeutet

Ein Agent wird in der Konsole nicht neu implementiert. Die Konsole bindet auf drei Wegen an die
bestehende Runtime des Agenten an:

1. **Identität.** Das Feld `profile` zeigt auf ein echtes Runtime-Profil. Alles, was die Konsole
   über diesen Agenten liest (Sessions, Leases, Delegationen), kommt aus dem `state.db` dieses
   Profils.
2. **Stimme (Chat).** `POST /api/chat` leitet einen Turn an das konfigurierte Modell des Agenten
   weiter. Der Agent antwortet als er selbst - mit seiner Persona und seinem Modell - über
   dieselbe Key-Auflösung, die die Runtime nutzt. Der Key wechselt nie in den Browser.
3. **Arbeit (Aufgaben).** Eine aus dem Büro angelegte Aufgabe wird mit `assignee = agent.profile`
   ins Aufgaben-Board geschrieben, also genau in das Feld, das der echte Dispatcher zum Routing
   nutzt. Ein im 3D-Raum erteilter "Auftrag" ist damit ein echter Dispatch, keine Simulation.

## Warum das wichtig ist

Der schwierige Teil eines Multi-Agenten-Systems ist nicht, einen Agenten klug zu machen; es ist,
viele Agenten rechenschaftsfähig zu halten. Die Bindung an echte Profile bedeutet: Die Konsole
zeigt *erkannte Aktivität* - einen echten Turn-Lease - statt der Selbstauskunft eines Agenten. Ein
Agent kann nicht *behaupten* zu arbeiten; der Lease existiert oder er existiert nicht. Die ehrliche
Grenze: Ein noch gültiger Lease belegt, dass ein Turn läuft, nicht dass sinnvoller Fortschritt
entsteht - das Büro ist eine wahrheitsgetreue Aktivitätsansicht, keine Fortschrittsgarantie.

## Personas und Routing

Jedes Profil trägt seine eigene Persona (einen System-Prompt) und sein eigenes Modell. Das Büro
überschreibt beides nicht. Das ist ebenso eine Governance-Eigenschaft wie eine technische: Die
Konsole hat keinen Codepfad, der Modell oder Provider eines Agenten ändern kann. Das sind
Betreiber-Änderungen, außerhalb der Konsole vorgenommen (siehe [governance.de.md](governance.de.md)).

## Hinweise zu den Modellen

Modelle sind hier bewusst auf Familienebene genannt. Die exakten Modell-IDs sind Konfiguration,
nicht Architektur, und ändern sich über die Zeit. Die Flotte nutzt drei Modellfamilien: ein
schnelles Flash-Modell für den Großteil, ein Flash-Modell einer anderen Familie fürs Debugging und
ein GPT-klassiges Modell für Zweitmeinung und Skript/Autor. Architektonisch ist die Form: jedes
Profil löst sein Modell aus seiner eigenen Konfiguration auf; nur ein globaler Fallback bleibt für Profile ohne eigene Angabe.
