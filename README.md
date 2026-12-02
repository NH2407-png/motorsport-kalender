# Motorsport-Kalender 2027

Abo-Kalender für Apple Kalender (funktioniert auch mit Google/Outlook): eine Datei pro Serie, alle Sessions (Trainings, Qualifying, Rennen), Uhrzeiten automatisch in deutscher Zeit, TV-Sender im Termin.

Termine mit **(vorläufig)** im Titel haben noch keine offizielle Uhrzeit; sie sind nach dem Muster der Vorsaison geschätzt und werden wöchentlich aktualisiert, sobald die Serien ihre Zeitpläne veröffentlichen.

## Abonnieren
- **iPhone:** Einstellungen → Apps → Kalender → Accounts → Account hinzufügen → Andere → Kalenderabo hinzufügen → Link einfügen.
- **Mac:** Kalender → Ablage → Neues Kalenderabonnement → Link einfügen, Ort „iCloud“, Aktualisieren „Jeden Tag“.
- Die Farbe ist pro Kalender voreingestellt und lässt sich in den Kalender-Infos ändern.

| Serie | Abo-Link | Farbe | TV in Deutschland |
|---|---|---|---|
| Formel 1 | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/formel-1.ics` | #E10600 | Sky Sport F1 / WOW (alle Sessions); ob RTL 2027 einzelne Rennen frei zeigt, ist offen |
| Formel 2 | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/formel-2.ics` | #4FC3F7 | Sky Sport F1 / WOW (bisher im Rahmen der F1-Wochenenden) |
| Formel 3 | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/formel-3.ics` | #9E9E9E | Sky Sport F1 / WOW (bisher im Rahmen der F1-Wochenenden) |
| IndyCar | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/indycar.ics` | #FFD600 | Sky Sport / WOW |
| WEC | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/wec.ics` | #0D47A1 | Eurosport / HBO Max (Rennen); alle Sessions im FIAWEC+-Stream |
| IMSA | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/imsa.ics` | #00BCD4 | kein deutscher TV-Sender; außerhalb der USA kostenloser Livestream auf YouTube (IMSA) und IMSA.tv, englischer Kommentar |
| European Le Mans Series | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/elms.ics` | #7B1FA2 | kostenloser Livestream auf dem offiziellen YouTube-Kanal |
| Asian Le Mans Series | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/asian-le-mans.ics` | #EC407A | kostenloser Livestream auf dem offiziellen YouTube-Kanal |
| NLS (Nürburgring Langstrecken-Serie) | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/nls-24h-nuerburgring.ics` | #827717 | 24h-Rennen: Nitro (Free-TV, komplett) + YouTube; NLS/Qualifiers: kostenloser YouTube-Stream |
| GT World Challenge Europe | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/gtwc-europe.ics` | #2E7D32 | kostenloser Livestream auf YouTube (GT World) |
| GT World Challenge America | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/gtwc-america.ics` | #43A047 | kostenloser Livestream auf YouTube (GT World) |
| GT World Challenge Asia | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/gtwc-asia.ics` | #66BB6A | kostenloser Livestream auf YouTube (GT World) |
| GT World Challenge Australia | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/gtwc-australia.ics` | #A5D6A7 | kostenloser Livestream auf YouTube (GT World) |
| Intercontinental GT Challenge | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/igtc.ics` | #1B5E20 | kostenloser Livestream auf YouTube (GT World) |
| DTM | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/dtm.ics` | #212121 | ProSieben + Joyn (Rennen); Trainings und Qualifyings im FAN TV Channel auf Joyn |
| NASCAR Cup Series | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/nascar-cup.ics` | #795548 | kein deutscher TV-Sender bekannt; Stream über NASCAR (international) |
| Rallye-WM (WRC) | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/wrc.ics` | #8BC34A | Sky Sport / WOW; jede Wertungsprüfung live bei Rally.TV (auch über DAZN); Highlights bei Sport1 |
| Rallye Dakar | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/dakar.ics` | #D7B377 | kein deutscher TV-Sender bekannt; Zusammenfassungen auf dakar.com |
| MotoGP (mit Moto2 & Moto3) | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/motogp.ics` | #FF6D00 | Sky Sport / WOW (alle Sessions); ausgewählte Rennen frei auf RTL; Qualifying + Sprint auch auf RTL+ |
| Isle of Man TT | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/isle-of-man-tt.ics` | #880E4F | TT+ (offizieller Stream) |
| FIA Karting-WM/EM | `https://raw.githubusercontent.com/NH2407-png/motorsport-kalender/main/calendars/fia-karting.ics` | #607D8B | kostenloser Livestream auf dem YouTube-Kanal FIA Karting |

## Technik
- `data/*.json` – Termine und Sessions (Ortszeit der Strecke + Zeitzone)
- `build.py` – erzeugt `calendars/*.ics` (Zeiten in UTC, stabile UIDs)
- `seed.py` – einmalige Erstbefüllung 2027
- `UPDATE.md` – Pflege-Anleitung für den wöchentlichen Update-Task
