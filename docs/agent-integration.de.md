🌐 [English](agent-integration.md) · [Deutsch](agent-integration.de.md) · [Repo-Start](../README.de.md)

# Agenten-Anbindung

Wie aus einer Flotte unabhängiger Agenten eine einzige Szene wird. Jeder Agent ist ein echtes,
separat konfiguriertes Runtime-Profil; das Büro ist eine Sicht auf diese Flotte, kein Wrapper um
ein einzelnes Modell.

## Die Flotte

Die Flotte ist in einer Datei deklariert (im Produkt-Repo privat gehalten). Jeder Eintrag
definiert Name, Rolle, Modell, Farbe, Schreibtischposition, Persona und - entscheidend - das
**Profil**, auf das er zeigt. Das Büro liest diese Datei beim Start.

| Agent | Rolle | Modellfamilie | Profil |
|---|---|---|---|
| Oktopus | Routing & Koordination | DeepSeek Flash | default |
| Ask GPT | Texte & Zweitmeinung | GPT-Klasse | gpt |
| Socialmedia | Video & Audio | DeepSeek Flash | frankscopes |
| Compliance | Prüfung & Regeln | DeepSeek Flash | compliance-nerd |
| Blender Pro | 3D & Blender | DeepSeek Flash | blender-nerd |
| WhatsApp Anrufe | WhatsApp-Anrufe | DeepSeek Flash | wacall |
| Debuggy (GLM) | Debug & Analyse | GLM Flash | debuggy |
| Senior Fullstack | Entwicklung | DeepSeek Flash | seniorfullstack |
| Ui/Ux Pro | Design & UX | DeepSeek Flash | ui-ux-genius |
| Reviewer | Lektorat & Review | DeepSeek Flash | reviewer |

Zehn Agenten erscheinen im Büro, jeder mit eigenem Schreibtisch. Die Runtime trägt zehn Profile mit
eigenem Zustand; die Kennzahlen zählen dementsprechend zehn. Die Namen oben sind die vom Betreiber
vergebenen Anzeigenamen; das Büro bildet jeden auf ein echtes Runtime-Profil ab.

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
nicht Architektur, und ändern sich über die Zeit. Architektonisch ist die Form: ein **günstiges
schnelles Modell für den Großteil der Flotte** und ein **stärkeres Modell für die Lektorats-Rolle**,
je Profil aus der Konfiguration aufgelöst statt hart verdrahtet.
