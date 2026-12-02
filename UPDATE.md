# Pflege-Anleitung (für den wöchentlichen Update-Task)

Ziel: vorläufige Uhrzeiten durch offizielle ersetzen, neue/verschobene Termine einpflegen, dann neu bauen und pushen.

## Ablauf
1. Für jede Datei in `data/*.json` prüfen, ob es für **kommende** Events (nächste ~8 Wochen zuerst, danach Rest der Saison) einen offiziellen Zeitplan gibt.
2. Gefundene Zeiten eintragen:
   - `start` = Ortszeit der Strecke (`YYYY-MM-DDTHH:MM`), Zeitzone steht im Event (`tz`)
   - `minutes` = Dauer
   - `confirmed: true`
   - `key` der Session **nie ändern** (sonst entstehen doppelte Termine im Kalender). Neue Sessions bekommen neue Keys.
   - Entfallene Sessions löschen.
3. Bei jeder geänderten Serie `updated` auf das heutige Datum setzen.
4. Neue Termine ergänzen (z. B. NLS 2027, FIA Karting 2027, Dakar-Etappen, GTWC-Australia-Lauf 6).
5. `python3 build.py` ausführen, Ausgabe prüfen, committen, pushen.

## Saisonwechsel (2028, 2029, ...)
Die Dateinamen in `calendars/` bleiben über alle Saisons gleich – die Abo-Links des Nutzers dürfen sich nie ändern.
- Sobald eine Serie ihren Kalender für die nächste Saison veröffentlicht (meist Juni–Dezember des Vorjahres), die neuen Events **in dieselbe JSON-Datei** eintragen.
- Event-`key` mit Jahr-Präfix vergeben, z. B. `2028-r01`, damit sie nie mit Events der Vorsaison kollidieren.
- Uhrzeiten nach dem Muster der laufenden Saison schätzen (`confirmed: false`), bis der offizielle Zeitplan erscheint.
- Events, die älter als die vorherige Saison sind, löschen (die gerade beendete Saison bleibt also noch ein Jahr sichtbar).
- `seed.py` ist nur die Erstbefüllung 2027 und wird **nicht** erneut ausgeführt (es würde gepflegte Daten überschreiben).

## Keine Doppelungen
Jedes Rennen steht nur in **einem** Kalender. Rennen, die zu mehreren Serien zählen, kommen in den Hauptkalender, nicht in `igtc.json`:
- 24h Spa → `gtwc-europe.json`
- Texas 8 Hour (bzw. das IGTC-Rennen in Amerika) → `gtwc-america.json`
- **24h Nürburgring – nur das Rennwochenende selbst** → `igtc.json` (gehört nicht zur NLS).
- **24h Qualifiers und 24h-Prolog** → `nls-24h-nuerburgring.json` (Wunsch des Nutzers: zählen für ihn zu den NLS-Läufen). Sonst enthält diese Datei die NLS-Läufe (Dateiname bleibt wegen der Abo-Links).
In `igtc.json` außerdem alle IGTC-Läufe ohne anderen Kalender (z. B. 12h Bathurst, Suzuka). Im Hauptkalender von Spa/Texas beim Event `"note": "Auch Lauf zur Intercontinental GT Challenge"` setzen.
Abweichende Sender für ein einzelnes Event: Feld `"tv"` im Event setzen (überschreibt das `tv` der Serie).

## Quellen pro Serie
| Datei | Offizielle Quelle für Zeitpläne |
|---|---|
| formel-1 | formula1.com/en/racing/<Jahr> (Session-Zeiten je GP) |
| formel-2 / formel-3 | fiaformula2.com / fiaformula3.com → Calendar |
| indycar | indycar.com/schedule |
| wec | fiawec.com → Calendar → Event → Timetable |
| imsa | imsa.com → WeatherTech Championship → Schedule |
| elms | europeanlemansseries.com → Calendar |
| asian-le-mans | asianlemansseries.com → Calendar |
| gtwc-europe / -america / -asia / -australia | gt-world-challenge-europe.com (bzw. -america, -asia, -australia) → Calendar → Timetable |
| igtc | intercontinentalgtchallenge.com, 24h-rennen.de (24h-Rennwochenende) |
| nls-24h-nuerburgring | nuerburgring-langstrecken-serie.de, 24h-rennen.de (Qualifiers, Prolog) |
| dtm | dtm.com → Kalender → Zeitplan |
| nascar-cup | nascar.com → Schedule (Start-Zeiten in ET) |
| wrc | wrc.com → Calendar → Itinerary |
| dakar | dakar.com → Route/Stages |
| motogp | motogp.com → Calendar → Event → Schedule |
| isle-of-man-tt | iomttraces.com → Schedule |
| fia-karting | fiakarting.com → Calendar |

## TV-Angaben
Stehen im Feld `tv` jeder Serie. Bei Rechteänderungen (z. B. Formel 1 ab 2028, RTL-Free-TV-Rennen 2027) anpassen.
