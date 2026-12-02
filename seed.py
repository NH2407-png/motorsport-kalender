#!/usr/bin/env python3
"""Einmalige Erstbefüllung von data/*.json für die Saison 2027.

Renntermine: offizielle Kalender 2027 (Stand 02.12.2026).
Uhrzeiten: geschätzt nach dem Muster der Saison 2026 (confirmed=false),
bis der offizielle Zeitplan erscheint. Danach pflegt update-Task die JSON-Dateien direkt.
"""
import json
import os
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
UPDATED = "2026-12-02"


def d(s):  # "2027-03-14" -> date
    return date.fromisoformat(s)


def S(key, title, race_day, offset, hhmm, minutes, note=None):
    day = race_day + timedelta(days=offset)
    out = {"key": key, "title": title, "start": f"{day.isoformat()}T{hhmm}",
           "minutes": minutes, "confirmed": False}
    if note:
        out["note"] = note
    return out


def ALLDAY(key, title, start_day, days=1, note=None):
    out = {"key": key, "title": title, "date": start_day.isoformat(), "days": days}
    if note:
        out["note"] = note
    return out


def hm_add(hhmm, minutes):
    h, m = map(int, hhmm.split(":"))
    t = h * 60 + m + minutes
    return f"{t // 60:02d}:{t % 60:02d}"


def save(series):
    series.setdefault("updated", UPDATED)
    with open(os.path.join(DATA, f"{series['id']}.json"), "w", encoding="utf-8") as f:
        json.dump(series, f, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- TV-Texte
TV = {
    "f1": "Sky Sport F1 / WOW (alle Sessions); ob RTL 2027 einzelne Rennen frei zeigt, ist offen",
    "f2": "Sky Sport F1 / WOW (bisher im Rahmen der F1-Wochenenden)",
    "indy": "Sky Sport / WOW",
    "wec": "Eurosport / HBO Max (Rennen); alle Sessions im FIAWEC+-Stream",
    "imsa": "kein deutscher TV-Sender bekannt; Stream über IMSA (international)",
    "nls": "24h-Rennen: Nitro (Free-TV, komplett) + YouTube; NLS/Qualifiers: kostenloser YouTube-Stream",
    "aco": "kostenloser Livestream auf dem offiziellen YouTube-Kanal",
    "sro": "kostenloser Livestream auf YouTube (GT World)",
    "dtm": "ProSieben + Joyn (Rennen); Trainings und Qualifyings im FAN TV Channel auf Joyn",
    "nascar": "kein deutscher TV-Sender bekannt; Stream über NASCAR (international)",
    "wrc": "Rally.TV (auch über DAZN), jede Wertungsprüfung live; Highlights bei Sport1",
    "dakar": "kein deutscher TV-Sender bekannt; Zusammenfassungen auf dakar.com",
    "motogp": "Sky Sport / WOW (alle Sessions); ausgewählte Rennen frei auf RTL; Qualifying + Sprint auch auf RTL+",
    "tt": "TT+ (offizieller Stream)",
    "kart": "kostenloser Livestream auf dem YouTube-Kanal FIA Karting",
}

# ================================================================ FORMEL 1 / 2 / 3
# (key, name, venue, tz, race_day, sprint, profile)
F1_EVENTS = [
    ("r01", "GP Bahrain", "Sakhir", "Asia/Bahrain", "2027-03-14", True, "bahrain"),
    ("r02", "GP Saudi-Arabien", "Jeddah", "Asia/Riyadh", "2027-03-21", False, "jeddah"),
    ("r03", "GP Australien", "Melbourne", "Australia/Melbourne", "2027-04-04", True, "melbourne"),
    ("r04", "GP Japan", "Suzuka", "Asia/Tokyo", "2027-04-11", True, "suzuka"),
    ("r05", "GP China", "Shanghai", "Asia/Shanghai", "2027-04-18", False, "shanghai"),
    ("r06", "GP Miami", "Miami", "America/New_York", "2027-05-02", False, "miami"),
    ("r07", "GP Kanada", "Montréal", "America/Toronto", "2027-05-23", True, "montreal"),
    ("r08", "GP Monaco", "Monte-Carlo", "Europe/Monaco", "2027-06-06", True, "euro"),
    ("r09", "GP Portugal", "Portimão", "Europe/Lisbon", "2027-06-20", False, "euro"),
    ("r10", "GP Großbritannien", "Silverstone", "Europe/London", "2027-07-04", True, "euro"),
    ("r11", "GP Österreich", "Spielberg", "Europe/Vienna", "2027-07-11", False, "euro"),
    ("r12", "GP Belgien", "Spa-Francorchamps", "Europe/Brussels", "2027-07-25", False, "euro"),
    ("r13", "GP Ungarn", "Budapest", "Europe/Budapest", "2027-08-01", False, "euro"),
    ("r14", "GP Italien", "Monza", "Europe/Rome", "2027-09-05", True, "euro"),
    ("r15", "GP Spanien", "Madrid", "Europe/Madrid", "2027-09-12", False, "euro"),
    ("r16", "GP Aserbaidschan", "Baku", "Asia/Baku", "2027-09-26", False, "baku"),
    ("r17", "GP Türkei", "Istanbul", "Europe/Istanbul", "2027-10-03", False, "euro"),
    ("r18", "GP Singapur", "Marina Bay", "Asia/Singapore", "2027-10-10", False, "singapore"),
    ("r19", "GP USA", "Austin", "America/Chicago", "2027-10-24", False, "austin"),
    ("r20", "GP Mexiko", "Mexiko-Stadt", "America/Mexico_City", "2027-10-31", False, "mexico"),
    ("r21", "GP São Paulo", "Interlagos", "America/Sao_Paulo", "2027-11-07", True, "saopaulo"),
    ("r22", "GP Las Vegas", "Las Vegas", "America/Los_Angeles", "2027-11-20", False, "vegas"),
    ("r23", "GP Katar", "Lusail", "Asia/Qatar", "2027-12-05", True, "qatar"),
    ("r24", "GP Abu Dhabi", "Yas Marina", "Asia/Dubai", "2027-12-12", True, "abudhabi"),
]
# normal: FP1, FP2 (Fr), FP3, Q (Sa), R (So) | sprint: FP1, SQ (Fr), Sprint, Q (Sa), R (So)
F1_PROFILES = {
    "euro":      {"n": ("13:30", "17:00", "12:30", "16:00", "15:00"), "s": ("12:30", "16:30", "12:00", "16:00", "15:00")},
    "bahrain":   {"n": ("14:30", "18:00", "15:30", "19:00", "18:00"), "s": ("14:30", "18:30", "15:00", "19:00", "18:00")},
    "jeddah":    {"n": ("16:30", "20:00", "16:30", "20:00", "20:00"), "s": None},
    "melbourne": {"n": ("12:30", "16:00", "12:30", "16:00", "15:00"), "s": ("12:30", "16:30", "11:00", "15:00", "15:00")},
    "suzuka":    {"n": ("11:30", "15:00", "11:30", "15:00", "14:00"), "s": ("11:30", "15:30", "11:00", "15:00", "14:00")},
    "shanghai":  {"n": ("11:30", "15:00", "11:30", "15:00", "15:00"), "s": None},
    "miami":     {"n": ("12:30", "16:00", "12:00", "16:00", "16:00"), "s": None},
    "montreal":  {"n": ("13:30", "17:00", "12:30", "16:00", "14:00"), "s": ("12:30", "16:30", "12:00", "16:00", "14:00")},
    "baku":      {"n": ("12:30", "16:00", "12:30", "16:00", "15:00"), "s": None},
    "singapore": {"n": ("17:30", "21:00", "17:30", "21:00", "20:00"), "s": None},
    "austin":    {"n": ("12:30", "16:00", "12:30", "16:00", "14:00"), "s": None},
    "mexico":    {"n": ("12:30", "16:00", "11:30", "15:00", "14:00"), "s": None},
    "saopaulo":  {"n": ("11:30", "15:00", "11:30", "15:00", "14:00"), "s": ("11:30", "15:30", "11:00", "15:00", "14:00")},
    "vegas":     {"n": ("18:30", "22:00", "18:30", "22:00", "22:00"), "s": None},
    "qatar":     {"n": ("16:30", "20:00", "17:30", "21:00", "19:00"), "s": ("16:30", "20:30", "17:00", "21:00", "19:00")},
    "abudhabi":  {"n": ("13:30", "17:00", "14:30", "18:00", "17:00"), "s": ("13:30", "17:30", "14:00", "18:00", "17:00")},
}


def f1_times(profile, sprint):
    p = F1_PROFILES[profile]
    return p["s"] if sprint else p["n"]


def seed_f1():
    events = []
    for key, name, venue, tz, rd, sprint, prof in F1_EVENTS:
        r = d(rd)
        t = f1_times(prof, sprint)
        if sprint:
            ss = [S("fp1", "1. Training", r, -2, t[0], 60),
                  S("sq", "Sprint-Qualifying", r, -2, t[1], 45),
                  S("sprint", "Sprint", r, -1, t[2], 30),
                  S("q", "Qualifying", r, -1, t[3], 60),
                  S("race", "Rennen", r, 0, t[4], 120)]
        else:
            ss = [S("fp1", "1. Training", r, -2, t[0], 60),
                  S("fp2", "2. Training", r, -2, t[1], 60),
                  S("fp3", "3. Training", r, -1, t[2], 60),
                  S("q", "Qualifying", r, -1, t[3], 60),
                  S("race", "Rennen", r, 0, t[4], 120)]
        events.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": ss,
                       **({"note": "Sprint-Wochenende"} if sprint else {})})
    events.insert(0, {"key": "test", "name": "Testfahrten", "venue": "Sakhir", "tz": "Asia/Bahrain",
                      "sessions": [ALLDAY("t", "Vorsaison-Tests", d("2027-02-24"), 4)]})
    save({"id": "formel-1", "name": "Formel 1", "short": "F1", "color": "#E10600",
          "tv": TV["f1"], "events": events})


F1_BY_VENUE = {e[2]: e for e in F1_EVENTS}


def junior(series_id, name, short, color, rounds, kind):
    """F2/F3: Zeiten abgeleitet aus dem F1-Wochenende am selben Ort."""
    events = []
    for i, (venue, label) in enumerate(rounds, 1):
        key_, f1name, venue_, tz, rd, sprint, prof = F1_BY_VENUE[venue]
        r = d(rd)
        fp1, _, _, q, race = (None, None, None, None, None)
        t = f1_times(prof, sprint)
        fp1, q, race = t[0], t[3], t[4]
        if kind == "f2":
            ss = [S("fp", "Training", r, -2, hm_add(fp1, -145), 45),
                  S("q", "Qualifying", r, -2, hm_add(fp1, 90), 30),
                  S("sprint", "Sprintrennen", r, -1, hm_add(q, -105), 45),
                  S("feature", "Hauptrennen", r, 0, hm_add(race, -290), 60)]
        else:
            ss = [S("fp", "Training", r, -2, hm_add(fp1, -240), 45),
                  S("q", "Qualifying", r, -2, hm_add(fp1, -95), 30),
                  S("sprint", "Sprintrennen", r, -1, hm_add(q, -390), 40),
                  S("feature", "Hauptrennen", r, 0, hm_add(race, -375), 45)]
        events.append({"key": f"r{i:02d}", "name": label, "venue": venue_, "tz": tz, "sessions": ss})
    save({"id": series_id, "name": name, "short": short, "color": color, "tv": TV["f2"], "events": events})


def seed_f2_f3():
    f2 = [("Sakhir", "Bahrain"), ("Jeddah", "Saudi-Arabien"), ("Melbourne", "Australien"),
          ("Montréal", "Kanada"), ("Monte-Carlo", "Monaco"), ("Silverstone", "Großbritannien"),
          ("Spielberg", "Österreich"), ("Monza", "Italien"), ("Madrid", "Spanien"),
          ("Baku", "Aserbaidschan"), ("Istanbul", "Türkei"), ("Mexiko-Stadt", "Mexiko"),
          ("Lusail", "Katar"), ("Yas Marina", "Abu Dhabi")]
    f3 = [("Sakhir", "Bahrain"), ("Jeddah", "Saudi-Arabien"), ("Melbourne", "Australien"),
          ("Montréal", "Kanada"), ("Monte-Carlo", "Monaco"), ("Silverstone", "Großbritannien"),
          ("Spielberg", "Österreich"), ("Monza", "Italien"), ("Madrid", "Spanien"),
          ("Istanbul", "Türkei")]
    junior("formel-2", "Formel 2", "F2", "#4FC3F7", f2, "f2")
    junior("formel-3", "Formel 3", "F3", "#9E9E9E", f3, "f3")


# ================================================================ INDYCAR
def seed_indycar():
    std = lambda r, race="12:30", rm=120: [
        S("p1", "1. Training", r, -2, "13:00", 75),
        S("p2", "2. Training", r, -1, "09:30", 60),
        S("q", "Qualifying", r, -1, "13:30", 90),
        S("final", "Abschlusstraining", r, -1, "17:00", 30),
        S("race", "Rennen", r, 0, race, rm)]
    E = []
    def ev(key, name, venue, tz, ss, note=None):
        e = {"key": key, "name": name, "venue": venue, "tz": tz, "sessions": ss}
        if note:
            e["note"] = note
        E.append(e)
    ev("r01", "St. Petersburg", "Streets of St. Petersburg", "America/New_York", std(d("2027-03-07")))
    r = d("2027-03-13")
    ev("r02", "Phoenix", "Phoenix Raceway", "America/Phoenix",
       [S("p1", "Training", r, -1, "12:00", 90), S("q", "Qualifying", r, -1, "17:00", 60),
        S("race", "Rennen", r, 0, "16:00", 120)])
    ev("r03", "Arlington", "Streets of Arlington", "America/Chicago", std(d("2027-03-21")))
    ev("r04", "Barber", "Barber Motorsports Park", "America/Chicago", std(d("2027-04-04")))
    ev("r05", "Long Beach", "Streets of Long Beach", "America/Los_Angeles", std(d("2027-04-18")))
    r = d("2027-05-15")
    ev("r06", "Indianapolis Road Course", "Indianapolis Motor Speedway", "America/Indiana/Indianapolis",
       [S("p1", "1. Training", r, -1, "09:30", 75), S("q", "Qualifying", r, -1, "14:30", 90),
        S("race", "Rennen", r, 0, "15:00", 120)])
    r = d("2027-05-30")
    ev("r07", "Indianapolis 500", "Indianapolis Motor Speedway", "America/Indiana/Indianapolis",
       [S("q1", "Qualifying Tag 1", r, -8, "11:00", 360),
        S("q2", "Qualifying Tag 2 (Top 12 + Pole)", r, -7, "12:00", 300),
        S("carb", "Carb Day (Abschlusstraining)", r, -2, "11:00", 120),
        S("race", "Indy 500", r, 0, "12:45", 210)])
    ev("r08", "Detroit", "Streets of Detroit", "America/Detroit", std(d("2027-06-06")))
    r = d("2027-06-13")
    ev("r09", "World Wide Technology Raceway", "Madison (St. Louis)", "America/Chicago",
       [S("p1", "Training", r, -1, "11:00", 90), S("q", "Qualifying", r, -1, "15:00", 60),
        S("race", "Rennen", r, 0, "14:00", 120)])
    ev("r10", "Road America", "Elkhart Lake", "America/Chicago", std(d("2027-06-27")))
    ev("r11", "Mid-Ohio", "Lexington", "America/New_York", std(d("2027-07-04")))
    ev("r12", "Barcelona", "Circuit de Barcelona-Catalunya", "Europe/Madrid", std(d("2027-07-18"), "15:00"))
    ev("r13", "Portland", "Portland International Raceway", "America/Los_Angeles", std(d("2027-08-01")))
    ev("r14", "Markham", "Streets of Markham", "America/Toronto", std(d("2027-08-15")))
    r = d("2027-08-29")
    ev("r15", "Milwaukee (Doppel)", "Milwaukee Mile", "America/Chicago",
       [S("p1", "Training", r, -2, "13:00", 90), S("q", "Qualifying", r, -1, "10:00", 60),
        S("race1", "Rennen 1", r, -1, "15:00", 120), S("race2", "Rennen 2", r, 0, "12:00", 120)])
    ev("r16", "Laguna Seca", "WeatherTech Raceway Laguna Seca", "America/Los_Angeles", std(d("2027-09-05")))
    save({"id": "indycar", "name": "IndyCar", "short": "IndyCar", "color": "#FFD600",
          "tv": TV["indy"], "events": E})


# ================================================================ WEC
def seed_wec():
    E = []
    def six(key, name, venue, tz, race_day, start, minutes, saturday=False):
        r = d(race_day)
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": [
            S("fp1", "1. Training", r, -2, "11:00", 90),
            S("fp2", "2. Training", r, -2, "16:00", 90),
            S("fp3", "3. Training", r, -1, "10:20", 60),
            S("q", "Qualifying + Hyperpole", r, -1, "15:00", 60),
            S("race", "Rennen", r, 0, start, minutes)]})
    six("r01", "Katar 1812 km", "Lusail", "Asia/Qatar", "2027-03-27", "13:00", 600)
    six("r02", "6h Imola", "Imola", "Europe/Rome", "2027-04-11", "13:00", 360)
    six("r03", "6h Silverstone", "Silverstone", "Europe/London", "2027-04-25", "12:00", 360)
    six("r04", "6h Spa", "Spa-Francorchamps", "Europe/Brussels", "2027-05-15", "13:00", 360)
    r = d("2027-06-12")
    E.append({"key": "r05", "name": "24h Le Mans", "venue": "Circuit de la Sarthe", "tz": "Europe/Paris", "sessions": [
        ALLDAY("test", "Testtag", r - timedelta(days=6)),
        S("fp1", "1. Training", r, -3, "14:00", 180),
        S("q", "Qualifying", r, -3, "19:00", 60),
        S("fp2", "2. Training", r, -3, "22:00", 120),
        S("fp3", "3. Training", r, -2, "14:00", 180),
        S("hp", "Hyperpole", r, -2, "19:30", 90),
        S("fp4", "4. Training", r, -2, "22:00", 120),
        S("wu", "Warm-up", r, 0, "12:00", 15),
        S("race", "Rennen (24h)", r, 0, "16:00", 1440)]})
    six("r06", "6h São Paulo", "Interlagos", "America/Sao_Paulo", "2027-07-11", "12:00", 360)
    six("r07", "Lone Star Le Mans", "Circuit of the Americas", "America/Chicago", "2027-09-12", "12:00", 360)
    six("r08", "6h Fuji", "Fuji Speedway", "Asia/Tokyo", "2027-09-26", "11:00", 360)
    six("r09", "8h Bahrain", "Sakhir", "Asia/Bahrain", "2027-11-06", "14:00", 480)
    save({"id": "wec", "name": "WEC", "short": "WEC", "color": "#0D47A1", "tv": TV["wec"], "events": E})


# ================================================================ IMSA
def seed_imsa():
    E = []
    def ev(key, name, venue, tz, ss):
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": ss})
    r = d("2027-01-30")
    ev("r01", "24h Daytona", "Daytona International Speedway", "America/New_York", [
        S("roarq", "Qualifying (Roar)", r, -6, "14:05", 45),
        S("p1", "1. Training", r, -2, "11:30", 90),
        S("p2", "2. Training", r, -2, "15:45", 90),
        S("night", "Nachttraining", r, -2, "19:00", 90),
        S("p4", "Abschlusstraining", r, -1, "10:00", 60),
        S("race", "Rennen (24h)", r, 0, "13:40", 1440)])
    r = d("2027-03-20")
    ev("r02", "12h Sebring", "Sebring International Raceway", "America/New_York", [
        S("p1", "1. Training", r, -2, "10:00", 90), S("p2", "2. Training", r, -2, "15:00", 90),
        S("night", "Nachttraining", r, -2, "19:00", 90), S("q", "Qualifying", r, -1, "11:20", 60),
        S("race", "Rennen (12h)", r, 0, "10:10", 720)])
    def sprint(key, name, venue, tz, race_day, start, minutes, saturday=False):
        r = d(race_day)
        ev(key, name, venue, tz, [
            S("p1", "1. Training", r, -2 if not saturday else -1, "10:00", 90),
            S("p2", "2. Training", r, -1 if not saturday else -1, "14:30" if saturday else "10:00", 60),
            S("q", "Qualifying", r, -1, "16:30" if saturday else "15:00", 60),
            S("race", "Rennen", r, 0, start, minutes)])
    sprint("r03", "Long Beach", "Long Beach Street Circuit", "America/Los_Angeles", "2027-04-17", "14:05", 100, True)
    sprint("r04", "Laguna Seca", "WeatherTech Raceway Laguna Seca", "America/Los_Angeles", "2027-05-02", "13:40", 160)
    sprint("r05", "Detroit", "Detroit Street Circuit", "America/Detroit", "2027-06-05", "12:40", 100, True)
    sprint("r06", "6h Watkins Glen", "Watkins Glen International", "America/New_York", "2027-06-27", "10:40", 360)
    sprint("r07", "Canadian Tire Motorsport Park", "Bowmanville", "America/Toronto", "2027-07-11", "12:05", 160)
    sprint("r08", "6h Road America", "Elkhart Lake", "America/Chicago", "2027-08-08", "11:10", 360)
    sprint("r09", "Virginia International Raceway", "Alton", "America/New_York", "2027-08-22", "13:30", 160)
    sprint("r10", "Battle on the Bricks", "Indianapolis Motor Speedway", "America/Indiana/Indianapolis", "2027-09-19", "14:05", 160)
    r = d("2027-10-09")
    ev("r11", "Petit Le Mans", "Michelin Raceway Road Atlanta", "America/New_York", [
        S("p1", "1. Training", r, -2, "10:30", 90), S("p2", "2. Training", r, -2, "15:00", 90),
        S("night", "Nachttraining", r, -2, "19:30", 90), S("q", "Qualifying", r, -1, "11:00", 60),
        S("race", "Rennen (10h)", r, 0, "12:10", 600)])
    save({"id": "imsa", "name": "IMSA", "short": "IMSA", "color": "#00BCD4", "tv": TV["imsa"], "events": E})


# ================================================================ ELMS + Asian LMS
def seed_elms():
    E = [{"key": "pro", "name": "Prolog", "venue": "Barcelona", "tz": "Europe/Madrid",
          "sessions": [ALLDAY("t", "Offizielle Testfahrten", d("2027-03-08"), 2)]}]
    def four(key, name, venue, tz, race_day, start, saturday=False):
        r = d(race_day)
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": [
            S("fp1", "1. Training", r, -2, "14:30", 90),
            S("fp2", "2. Training", r, -1, "09:30", 90),
            S("q", "Qualifying", r, -1, "14:00", 60),
            S("race", "Rennen (4h)", r, 0, start, 240)]})
    four("r01", "4h Barcelona", "Circuit de Barcelona-Catalunya", "Europe/Madrid", "2027-03-14", "11:30")
    four("r02", "4h Le Castellet", "Circuit Paul Ricard", "Europe/Paris", "2027-05-02", "11:30")
    four("r03", "4h Imola", "Imola", "Europe/Rome", "2027-07-04", "11:30")
    four("r04", "4h Spa", "Spa-Francorchamps", "Europe/Brussels", "2027-08-22", "11:30")
    four("r05", "4h Silverstone", "Silverstone", "Europe/London", "2027-09-05", "11:30")
    four("r06", "4h Portimão", "Portimão", "Europe/Lisbon", "2027-10-02", "16:00")
    save({"id": "elms", "name": "European Le Mans Series", "short": "ELMS", "color": "#7B1FA2",
          "tv": TV["aco"], "events": E})


def seed_aslms():
    E = []
    def dbl(key, name, venue, tz, sunday):
        r = d(sunday)
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": [
            S("fp1", "1. Training", r, -2, "10:00", 90),
            S("fp2", "2. Training", r, -2, "15:00", 90),
            S("q1", "Qualifying Rennen 1", r, -1, "09:00", 60),
            S("race1", "Rennen 1 (4h)", r, -1, "13:00", 240),
            S("q2", "Qualifying Rennen 2", r, 0, "08:30", 60),
            S("race2", "Rennen 2 (4h)", r, 0, "11:30", 240)]})
    dbl("r34", "Jerez", "Circuito de Jerez", "Europe/Madrid", "2027-01-17")
    dbl("r56", "Portimão", "Autódromo Internacional do Algarve", "Europe/Lisbon", "2027-02-21")
    save({"id": "asian-le-mans", "name": "Asian Le Mans Series", "short": "AsLMS", "color": "#EC407A",
          "tv": TV["aco"],
          "note": "Saison 2026/27 als ‚Winter Le Mans Series‘ in Europa; Läufe 1+2 (Le Castellet, Nov. 2026) sind bereits gefahren.",
          "events": E})


# ================================================================ SRO: GTWC + IGTC
def gtwc_sprint(r):
    return [S("fp", "Freies Training", r, -2, "11:00", 60),
            S("pq", "Pre-Qualifying", r, -2, "15:30", 60),
            S("q1", "Qualifying 1", r, -1, "09:15", 60),
            S("race1", "Rennen 1", r, -1, "14:45", 60),
            S("q2", "Qualifying 2", r, 0, "09:00", 60),
            S("race2", "Rennen 2", r, 0, "14:15", 60)]


def gtwc_endu3h(r):
    return [S("fp", "Freies Training", r, -1, "10:30", 90),
            S("pq", "Pre-Qualifying", r, -1, "14:30", 60),
            S("q", "Qualifying", r, -1, "18:15", 70),
            S("race", "Rennen (3h)", r, 0, "15:00", 180)]


def spa24(r):  # r = Renntag (Samstag)
    return [S("fp", "Freies Training", r, -2, "13:00", 90),
            S("pq", "Pre-Qualifying", r, -2, "17:30", 60),
            S("q", "Qualifying", r, -2, "20:45", 60),
            S("sp", "Superpole", r, -1, "16:15", 60),
            S("wu", "Warm-up", r, 0, "11:30", 20),
            S("race", "Rennen (24h)", r, 0, "16:30", 1440)]


def nur24(r):  # r = Renntag (Samstag)
    return [S("q1", "Qualifying 1", r, -2, "13:15", 120),
            S("q2", "Qualifying 2 (Nacht)", r, -2, "20:15", 150),
            S("tq1", "Top-Qualifying 1", r, -1, "08:50", 35),
            S("tq2", "Top-Qualifying 2", r, -1, "09:45", 35),
            S("q3", "Qualifying 3", r, -1, "11:55", 115),
            S("race", "Rennen (24h)", r, 0, "15:00", 1440)]


def seed_sro():
    eu = []
    def add(lst, key, name, venue, tz, ss, note=None):
        e = {"key": key, "name": name, "venue": venue, "tz": tz, "sessions": ss}
        if note:
            e["note"] = note
        lst.append(e)
    r = d("2027-04-17")
    add(eu, "r01", "6h Le Castellet (Endurance)", "Circuit Paul Ricard", "Europe/Paris",
        [S("fp", "Freies Training", r, -1, "11:30", 90), S("pq", "Pre-Qualifying", r, -1, "16:00", 60),
         S("q", "Qualifying", r, 0, "10:30", 70), S("race", "Rennen (6h)", r, 0, "18:00", 360)])
    add(eu, "r02", "Brands Hatch (Sprint)", "Brands Hatch", "Europe/London", gtwc_sprint(d("2027-05-02")))
    add(eu, "r03", "Imola (Endurance)", "Imola", "Europe/Rome", gtwc_endu3h(d("2027-05-23")))
    add(eu, "r04", "24h Spa (Endurance)", "Spa-Francorchamps", "Europe/Brussels", spa24(d("2027-06-26")))
    add(eu, "r05", "Misano (Sprint)", "Misano", "Europe/Rome", gtwc_sprint(d("2027-07-18")))
    add(eu, "r06", "Magny-Cours (Sprint)", "Magny-Cours", "Europe/Paris", gtwc_sprint(d("2027-08-01")))
    add(eu, "r07", "Nürburgring (Endurance)", "Nürburgring GP-Strecke", "Europe/Berlin", gtwc_endu3h(d("2027-08-29")))
    add(eu, "r08", "Zandvoort (Sprint)", "Zandvoort", "Europe/Amsterdam", gtwc_sprint(d("2027-09-19")))
    add(eu, "r09", "Hungaroring (Sprint)", "Budapest", "Europe/Budapest", gtwc_sprint(d("2027-10-03")))
    add(eu, "r10", "Barcelona (Endurance)", "Circuit de Barcelona-Catalunya", "Europe/Madrid", gtwc_endu3h(d("2027-10-24")))
    save({"id": "gtwc-europe", "name": "GT World Challenge Europe", "short": "GTWC EU", "color": "#2E7D32",
          "tv": TV["sro"], "events": eu})

    am = []
    def three(r):
        return [S("p1", "1. Training", r, -2, "11:00", 90), S("p2", "2. Training", r, -2, "15:30", 90),
                S("q", "Qualifying", r, -1, "11:00", 60), S("race", "Rennen (3h)", r, 0, "12:00", 180)]
    add(am, "r01", "Sonoma", "Sonoma Raceway", "America/Los_Angeles", three(d("2027-04-04")))
    r = d("2027-05-09")
    add(am, "r02", "Texas 8 Hour", "Circuit of the Americas", "America/Chicago",
        [S("p1", "Training", r, -2, "11:00", 120), S("q", "Qualifying", r, -1, "15:00", 60),
         S("race", "Rennen (8h)", r, 0, "10:00", 480)], "Auch Lauf zur Intercontinental GT Challenge")
    add(am, "r03", "Watkins Glen", "Watkins Glen International", "America/New_York", three(d("2027-05-23")))
    add(am, "r04", "Road Atlanta", "Michelin Raceway Road Atlanta", "America/New_York", three(d("2027-06-20")))
    add(am, "r05", "Road America", "Elkhart Lake", "America/Chicago", three(d("2027-08-29")))
    add(am, "r06", "Barber", "Barber Motorsports Park", "America/Chicago", three(d("2027-09-12")))
    add(am, "r07", "Indianapolis", "Indianapolis Motor Speedway", "America/Indiana/Indianapolis", three(d("2027-10-03")))
    save({"id": "gtwc-america", "name": "GT World Challenge America", "short": "GTWC AM", "color": "#43A047",
          "tv": TV["sro"], "events": am})

    asia = []
    def two(r, sat_race="15:15", sun_race="11:30"):
        return [S("fp1", "1. Training", r, -2, "10:00", 60), S("fp2", "2. Training", r, -2, "14:00", 60),
                S("q1", "Qualifying 1", r, -1, "09:00", 30), S("race1", "Rennen 1", r, -1, sat_race, 60),
                S("q2", "Qualifying 2", r, 0, "09:00", 30), S("race2", "Rennen 2", r, 0, sun_race, 60)]
    add(asia, "r01", "Sepang", "Sepang International Circuit", "Asia/Kuala_Lumpur", two(d("2027-04-04")))
    add(asia, "r02", "Buriram", "Chang International Circuit", "Asia/Bangkok", two(d("2027-05-02")))
    add(asia, "r03", "Suzuka", "Suzuka", "Asia/Tokyo", two(d("2027-06-13")))
    add(asia, "r04", "Fuji", "Fuji Speedway", "Asia/Tokyo", two(d("2027-07-11")))
    add(asia, "r05", "Peking", "Beijing Street Circuit", "Asia/Shanghai", two(d("2027-10-03")))
    add(asia, "r06", "Shanghai", "Shanghai International Circuit", "Asia/Shanghai", two(d("2027-10-24")))
    save({"id": "gtwc-asia", "name": "GT World Challenge Asia", "short": "GTWC Asia", "color": "#66BB6A",
          "tv": TV["sro"], "events": asia})

    au = []
    add(au, "r01", "Phillip Island", "Phillip Island", "Australia/Melbourne", two(d("2027-04-18"), "15:00", "12:00"))
    add(au, "r02", "The Bend", "The Bend Motorsport Park", "Australia/Adelaide", two(d("2027-05-30"), "15:00", "12:00"))
    add(au, "r03", "Sydney", "Sydney Motorsport Park", "Australia/Sydney", two(d("2027-07-25"), "15:00", "12:00"))
    add(au, "r04", "Queensland", "Queensland Raceway", "Australia/Brisbane", two(d("2027-09-19"), "15:00", "12:00"))
    add(au, "r05", "Bathurst", "Mount Panorama", "Australia/Sydney", two(d("2027-10-31"), "15:00", "12:00"))
    save({"id": "gtwc-australia", "name": "GT World Challenge Australia", "short": "GTWC AUS", "color": "#A5D6A7",
          "tv": TV["sro"], "note": "Lauf 6 noch nicht bekannt gegeben.", "events": au})

    ig = []
    r = d("2027-02-14")
    add(ig, "r01", "12h Bathurst", "Mount Panorama", "Australia/Sydney",
        [S("p", "Training", r, -2, "09:00", 120), S("q", "Qualifying", r, -1, "11:00", 60),
         S("shoot", "Top-10-Shootout", r, -1, "15:30", 40), S("race", "Rennen (12h)", r, 0, "05:45", 720)])
    r = d("2027-05-09")
    add(ig, "r02", "Texas 8 Hour", "Circuit of the Americas", "America/Chicago",
        [S("p1", "Training", r, -2, "11:00", 120), S("q", "Qualifying", r, -1, "15:00", 60),
         S("race", "Rennen (8h)", r, 0, "10:00", 480)])
    add(ig, "r03", "24h Nürburgring", "Nürburgring Nordschleife", "Europe/Berlin", nur24(d("2027-05-29")))
    add(ig, "r04", "24h Spa", "Spa-Francorchamps", "Europe/Brussels", spa24(d("2027-06-26")))
    r = d("2027-09-05")
    add(ig, "r05", "Suzuka 1000 km", "Suzuka", "Asia/Tokyo",
        [S("p", "Training", r, -1, "10:00", 90), S("q", "Qualifying", r, -1, "14:30", 60),
         S("race", "Rennen (1000 km)", r, 0, "12:00", 360)], "Gemeinsames Event mit der Super GT")
    save({"id": "igtc", "name": "Intercontinental GT Challenge", "short": "IGTC", "color": "#1B5E20",
          "tv": TV["sro"], "events": ig})


# ================================================================ NLS + 24h Nürburgring
def seed_nls():
    E = []
    E.append({"key": "pro", "name": "24h-Prolog", "venue": "Nürburgring Nordschleife", "tz": "Europe/Berlin",
              "sessions": [ALLDAY("t", "Testfahrten / Prolog", d("2027-04-02"), 2)]})
    r = d("2027-05-02")
    E.append({"key": "qual", "name": "24h Qualifiers", "venue": "Nürburgring Nordschleife", "tz": "Europe/Berlin",
              "sessions": [S("q", "Qualifying", r, -2, "15:00", 120),
                           S("race1", "Rennen 1", r, -1, "17:25", 275),
                           S("tq", "Top-Qualifying", r, 0, "10:35", 95),
                           S("race2", "Rennen 2", r, 0, "12:55", 275)]})
    E.append({"key": "24h", "name": "24h-Rennen", "venue": "Nürburgring Nordschleife", "tz": "Europe/Berlin",
              "sessions": nur24(d("2027-05-29"))})
    save({"id": "nls-24h-nuerburgring", "name": "NLS & 24h Nürburgring", "short": "Nordschleife",
          "color": "#827717", "tv": TV["nls"],
          "note": "NLS-Termine 2027 noch nicht veröffentlicht – werden ergänzt, sobald sie feststehen.",
          "events": E})


# ================================================================ DTM
def seed_dtm():
    rounds = [("r01", "Red Bull Ring", "Spielberg", "Europe/Vienna", "2027-04-25"),
              ("r02", "Oschersleben", "Motorsport Arena Oschersleben", "Europe/Berlin", "2027-05-09"),
              ("r03", "Lausitzring", "DEKRA Lausitzring", "Europe/Berlin", "2027-06-20"),
              ("r04", "Norisring", "Nürnberg", "Europe/Berlin", "2027-07-04"),
              ("r05", "Zandvoort", "Circuit Zandvoort", "Europe/Amsterdam", "2027-08-08"),
              ("r06", "Nürburgring", "Nürburgring GP-Strecke", "Europe/Berlin", "2027-08-22"),
              ("r07", "Sachsenring", "Hohenstein-Ernstthal", "Europe/Berlin", "2027-09-26"),
              ("r08", "Hockenheim", "Hockenheimring", "Europe/Berlin", "2027-10-10")]
    E = []
    for key, name, venue, tz, rd in rounds:
        r = d(rd)
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": [
            S("fp1", "1. Training", r, -2, "12:00", 45), S("fp2", "2. Training", r, -2, "16:20", 45),
            S("q1", "Qualifying 1", r, -1, "09:45", 20), S("race1", "Rennen 1", r, -1, "13:30", 60),
            S("q2", "Qualifying 2", r, 0, "09:00", 20), S("race2", "Rennen 2", r, 0, "13:30", 60)]})
    save({"id": "dtm", "name": "DTM", "short": "DTM", "color": "#212121", "tv": TV["dtm"], "events": E})


# ================================================================ NASCAR Cup
NY, CHI, PHX, LA, IND = "America/New_York", "America/Chicago", "America/Phoenix", "America/Los_Angeles", "America/Indiana/Indianapolis"
DEFAULT_START = {NY: "15:00", CHI: "14:00", PHX: "12:30", LA: "12:30", IND: "14:00", "America/Detroit": "15:00"}


def seed_nascar():
    races = [
        ("clash", "The Clash", "Daytona", NY, "2027-02-13", "20:00", 150, "Showrennen ohne Punkte"),
        ("r01", "Daytona 500", "Daytona", NY, "2027-02-21", "14:30", 240, None),
        ("r02", "Atlanta", "EchoPark Speedway", NY, "2027-02-28", None, 210, None),
        ("r03", "COTA", "Circuit of the Americas", CHI, "2027-03-07", None, 180, None),
        ("r04", "Phoenix", "Phoenix Raceway", PHX, "2027-03-14", None, 180, None),
        ("r05", "Las Vegas", "Las Vegas Motor Speedway", LA, "2027-03-21", None, 210, None),
        ("r06", "Darlington", "Darlington Raceway", NY, "2027-04-04", None, 240, None),
        ("r07", "Bristol", "Bristol Motor Speedway", NY, "2027-04-11", None, 210, None),
        ("r08", "Martinsville", "Martinsville Speedway", NY, "2027-04-18", None, 210, None),
        ("r09", "Talladega", "Talladega Superspeedway", CHI, "2027-04-25", None, 210, None),
        ("r10", "Texas", "Texas Motor Speedway", CHI, "2027-05-02", None, 210, None),
        ("r11", "Kansas", "Kansas Speedway", CHI, "2027-05-09", None, 210, None),
        ("r12", "Dover", "Dover Motor Speedway", NY, "2027-05-16", None, 210, None),
        ("allstar", "All-Star Race", "North Wilkesboro Speedway", NY, "2027-05-23", "20:00", 150, "Showrennen ohne Punkte"),
        ("r13", "Coca-Cola 600", "Charlotte Motor Speedway", NY, "2027-05-30", "18:00", 300, None),
        ("r14", "Nashville", "Nashville Superspeedway", CHI, "2027-06-06", None, 210, None),
        ("r15", "Pocono", "Pocono Raceway", NY, "2027-06-13", None, 210, None),
        ("r16", "Michigan", "Michigan International Speedway", "America/Detroit", "2027-06-20", None, 210, None),
        ("r17", "Chicagoland", "Chicagoland Speedway", CHI, "2027-06-27", None, 210, None),
        ("r18", "Iowa", "Iowa Speedway", CHI, "2027-07-04", None, 210, None),
        ("r19", "Sonoma", "Sonoma Raceway", LA, "2027-07-11", None, 180, None),
        ("r20", "Atlanta (Sommer)", "EchoPark Speedway", NY, "2027-07-18", None, 210, None),
        ("r21", "Indianapolis", "Indianapolis Motor Speedway", IND, "2027-07-25", None, 210, None),
        ("r22", "San Diego", "Naval Base Coronado", LA, "2027-08-01", None, 180, None),
        ("r23", "Bristol (Nacht)", "Bristol Motor Speedway", NY, "2027-08-14", "19:30", 210, None),
        ("r24", "WWT Raceway", "Madison (St. Louis)", CHI, "2027-08-22", None, 210, None),
        ("r25", "Daytona (Nacht)", "Daytona", NY, "2027-08-28", "19:30", 210, None),
        ("r26", "Darlington (Saisonfinale reguläre Saison)", "Darlington Raceway", NY, "2027-09-05", "18:00", 240, None),
        ("r27", "Richmond (Chase 1)", "Richmond Raceway", NY, "2027-09-11", "19:00", 210, None),
        ("r28", "Watkins Glen (Chase 2)", "Watkins Glen International", NY, "2027-09-19", None, 180, None),
        ("r29", "New Hampshire (Chase 3)", "New Hampshire Motor Speedway", NY, "2027-09-26", None, 210, None),
        ("r30", "Kansas (Chase 4)", "Kansas Speedway", CHI, "2027-10-03", None, 210, None),
        ("r31", "Las Vegas (Chase 5)", "Las Vegas Motor Speedway", LA, "2027-10-10", None, 210, None),
        ("r32", "Charlotte (Chase 6)", "Charlotte Motor Speedway", NY, "2027-10-17", None, 210, None),
        ("r33", "Phoenix (Chase 7)", "Phoenix Raceway", PHX, "2027-10-24", None, 180, None),
        ("r34", "Talladega (Chase 8)", "Talladega Superspeedway", CHI, "2027-10-31", None, 210, None),
        ("r35", "Martinsville (Chase 9)", "Martinsville Speedway", NY, "2027-11-07", None, 210, None),
        ("r36", "Homestead (Finale)", "Homestead-Miami Speedway", NY, "2027-11-14", None, 210, None),
    ]
    E = []
    for key, name, venue, tz, rd, start, minutes, note in races:
        r = d(rd)
        start = start or DEFAULT_START[tz]
        if key == "r01":
            ss = [S("pole", "Pole-Qualifying", r, -4, "20:15", 90),
                  S("duels", "Duel-Rennen (Startaufstellung)", r, -3, "19:00", 150),
                  S("p", "Training", r, -2, "17:30", 60),
                  S("race", "Rennen", r, 0, start, minutes)]
        else:
            night = start >= "18:00"
            off = -1 if not night else -1
            ss = [S("p", "Training", r, off, "10:35" if not night else "14:35", 50),
                  S("q", "Qualifying", r, off, "11:40" if not night else "15:40", 60),
                  S("race", "Rennen", r, 0, start, minutes)]
        e = {"key": key, "name": name, "venue": venue, "tz": tz, "sessions": ss}
        if note:
            e["note"] = note
        E.append(e)
    save({"id": "nascar-cup", "name": "NASCAR Cup Series", "short": "NASCAR", "color": "#795548",
          "tv": TV["nascar"], "events": E})


# ================================================================ WRC
def seed_wrc():
    rallies = [("r01", "Rallye Monte-Carlo", "Monaco/Gap", "Europe/Monaco", "2027-01-21"),
               ("r02", "Rallye Schweden", "Umeå", "Europe/Stockholm", "2027-02-18"),
               ("r03", "Safari Rallye Kenia", "Naivasha", "Africa/Nairobi", "2027-03-18"),
               ("r04", "Rallye Kroatien", "Zagreb", "Europe/Zagreb", "2027-04-08"),
               ("r05", "Rallye Islas Canarias", "Gran Canaria", "Atlantic/Canary", "2027-05-06"),
               ("r06", "Rallye Japan", "Toyota City", "Asia/Tokyo", "2027-06-03"),
               ("r07", "Akropolis-Rallye", "Griechenland", "Europe/Athens", "2027-06-24"),
               ("r08", "Rally d'Italia", "Rom/Latium", "Europe/Rome", "2027-07-08"),
               ("r09", "Rallye Estland", "Tartu", "Europe/Tallinn", "2027-07-22"),
               ("r10", "Rallye Finnland", "Jyväskylä", "Europe/Helsinki", "2027-07-29"),
               ("r11", "Rally US", "Tennessee/Kentucky", "America/New_York", "2027-08-26"),
               ("r12", "Rallye Schottland", "Schottland", "Europe/London", "2027-09-30"),
               ("r13", "Rallye Paraguay", "Paraguay", "America/Asuncion", "2027-10-21"),
               ("r14", "Rallye Chile Biobío", "Concepción", "America/Santiago", "2027-11-04"),
               ("r15", "Rallye Saudi-Arabien", "Saudi-Arabien", "Asia/Riyadh", "2027-11-25")]
    E = []
    for key, name, venue, tz, thu in rallies:
        t = d(thu)
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": [
            S("shake", "Shakedown", t, 0, "09:00", 180),
            S("day1", "Tag 1 (Wertungsprüfungen)", t, 1, "08:00", 660),
            S("day2", "Tag 2 (Wertungsprüfungen)", t, 2, "08:00", 660),
            S("day3", "Tag 3 (Wertungsprüfungen)", t, 3, "08:00", 300),
            S("ps", "Power Stage", t, 3, "13:15", 30)]})
    save({"id": "wrc", "name": "Rallye-WM (WRC)", "short": "WRC", "color": "#8BC34A", "tv": TV["wrc"], "events": E})


# ================================================================ Dakar
def seed_dakar():
    E = [{"key": "2027", "name": "Rallye Dakar", "venue": "Loulé (Portugal) → Marrakesch (Marokko)",
          "tz": "Europe/Lisbon", "sessions": [
              ALLDAY("pro", "Prolog (Loulé/Faro)", d("2027-01-09")),
              ALLDAY("stages", "Etappen 1–12 inkl. Ruhetag in Agadir", d("2027-01-10"), 13),
              ALLDAY("finish", "Zieleinlauf Marrakesch", d("2027-01-23"))]}]
    save({"id": "dakar", "name": "Rallye Dakar", "short": "Dakar", "color": "#D7B377", "tv": TV["dakar"],
          "note": "Einzelne Etappentermine werden ergänzt, sobald das Roadbook veröffentlicht ist.", "events": E})


# ================================================================ MotoGP
MOTOGP = [("r01", "GP Thailand", "Buriram", "Asia/Bangkok", "2027-03-07", 60),
          ("r02", "GP Katar", "Lusail", "Asia/Qatar", "2027-03-14", 300),
          ("r03", "GP Brasilien", "Goiânia", "America/Sao_Paulo", "2027-04-04", 0),
          ("r04", "GP Argentinien", "Buenos Aires", "America/Argentina/Buenos_Aires", "2027-04-11", 0),
          ("r05", "GP USA", "Austin", "America/Chicago", "2027-04-25", 0),
          ("r06", "GP Spanien", "Jerez", "Europe/Madrid", "2027-05-09", 0),
          ("r07", "GP Frankreich", "Le Mans", "Europe/Paris", "2027-05-16", 0),
          ("r08", "GP Italien", "Mugello", "Europe/Rome", "2027-05-30", 0),
          ("r09", "GP Katalonien", "Barcelona", "Europe/Madrid", "2027-06-13", 0),
          ("r10", "GP Niederlande", "Assen", "Europe/Amsterdam", "2027-06-27", 0),
          ("r11", "GP Deutschland", "Sachsenring", "Europe/Berlin", "2027-07-11", 0),
          ("r12", "GP Tschechien", "Brünn", "Europe/Prague", "2027-07-18", 0),
          ("r13", "GP Großbritannien", "Silverstone", "Europe/London", "2027-08-15", 0),
          ("r14", "GP Österreich", "Spielberg", "Europe/Vienna", "2027-08-29", 0),
          ("r15", "GP San Marino", "Misano", "Europe/Rome", "2027-09-12", 0),
          ("r16", "GP Aragón", "MotorLand Aragón", "Europe/Madrid", "2027-09-19", 0),
          ("r17", "GP Portugal", "Portimão", "Europe/Lisbon", "2027-10-03", 0),
          ("r18", "GP Japan", "Motegi", "Asia/Tokyo", "2027-10-17", 0),
          ("r19", "GP Malaysia", "Sepang", "Asia/Kuala_Lumpur", "2027-10-24", 0),
          ("r20", "GP Indonesien", "Mandalika", "Asia/Makassar", "2027-10-31", 60),
          ("r21", "GP Australien", "Adelaide", "Australia/Adelaide", "2027-11-14", 0),
          ("r22", "GP Valencia", "Valencia", "Europe/Madrid", "2027-11-28", 0)]
MOTOGP_TEMPLATE = [  # (key, title, day offset, local time, minutes)
    ("m3fp1", "Moto3 · 1. Training", -2, "09:00", 35), ("m2fp1", "Moto2 · 1. Training", -2, "09:50", 40),
    ("mgfp1", "MotoGP · 1. Training", -2, "10:45", 45), ("m3p", "Moto3 · Practice", -2, "13:15", 35),
    ("m2p", "Moto2 · Practice", -2, "14:05", 40), ("mgp", "MotoGP · Practice", -2, "15:00", 60),
    ("m3fp2", "Moto3 · 2. Training", -1, "08:40", 30), ("m2fp2", "Moto2 · 2. Training", -1, "09:25", 30),
    ("mgfp2", "MotoGP · 2. Training", -1, "10:10", 30), ("mgq1", "MotoGP · Qualifying 1", -1, "10:50", 15),
    ("mgq2", "MotoGP · Qualifying 2", -1, "11:15", 15), ("m3q", "Moto3 · Qualifying", -1, "12:50", 35),
    ("m2q", "Moto2 · Qualifying", -1, "13:45", 35), ("mgsp", "MotoGP · Sprint", -1, "15:00", 30),
    ("mgwu", "MotoGP · Warm-up", 0, "09:40", 10), ("m3r", "Moto3 · Rennen", 0, "11:00", 40),
    ("m2r", "Moto2 · Rennen", 0, "12:15", 40), ("mgr", "MotoGP · Rennen", 0, "14:00", 45)]


def seed_motogp():
    E = []
    for key, name, venue, tz, rd, shift in MOTOGP:
        r = d(rd)
        E.append({"key": key, "name": name, "venue": venue, "tz": tz, "sessions": [
            S(k, t, r, off, hm_add(hhmm, shift), mins) for k, t, off, hhmm, mins in MOTOGP_TEMPLATE]})
    save({"id": "motogp", "name": "MotoGP (mit Moto2 & Moto3)", "short": "MotoGP", "color": "#FF6D00",
          "tv": TV["motogp"], "events": E})


# ================================================================ Isle of Man TT
def seed_tt():
    tz = "Europe/Isle_of_Man"
    q = [S(f"q{i}", "Qualifying", d("2027-05-31") + timedelta(days=i), 0, "18:00", 150) for i in range(5)]
    for i, s_ in enumerate(q):
        s_["key"] = f"q{i + 1}"
        s_["title"] = f"Qualifying {i + 1}"
    races = [S("sbk", "Superbike TT (6 Runden)", d("2027-06-05"), 0, "11:00", 110),
             S("ss1", "Supersport TT Rennen 1 (4 Runden)", d("2027-06-06"), 0, "11:00", 75),
             ALLDAY("res1", "Reservetag", d("2027-06-07")),
             S("stk", "Superstock TT (4 Runden)", d("2027-06-08"), 0, "10:45", 75),
             S("sc1", "Sidecar TT Rennen 1 (2 Runden)", d("2027-06-08"), 0, "13:45", 45, "Sidecar-Klasse nur unter Vorbehalt"),
             S("ss2", "Supersport TT Rennen 2 (4 Runden)", d("2027-06-09"), 0, "10:45", 75),
             S("spb1", "Sportbike TT Rennen 1 (4 Runden)", d("2027-06-09"), 0, "13:30", 80),
             ALLDAY("res2", "Reservetag", d("2027-06-10")),
             S("senior", "100. Senior TT (6 Runden)", d("2027-06-11"), 0, "11:00", 110),
             S("sc2", "Sidecar TT Rennen 2 (2 Runden)", d("2027-06-12"), 0, "10:45", 45, "Sidecar-Klasse nur unter Vorbehalt"),
             S("spb2", "Sportbike TT Rennen 2 (4 Runden)", d("2027-06-12"), 0, "13:30", 80)]
    E = [{"key": "2027", "name": "Isle of Man TT", "venue": "Snaefell Mountain Course, Isle of Man", "tz": tz,
          "sessions": q + races}]
    save({"id": "isle-of-man-tt", "name": "Isle of Man TT", "short": "TT", "color": "#880E4F", "tv": TV["tt"], "events": E})


# ================================================================ Kart
def seed_kart():
    save({"id": "fia-karting", "name": "FIA Karting-WM/EM", "short": "Kart", "color": "#607D8B", "tv": TV["kart"],
          "note": "Kalender 2027 noch nicht veröffentlicht – Termine werden ergänzt, sobald die FIA sie bestätigt.",
          "events": []})


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    for fn in (seed_f1, seed_f2_f3, seed_indycar, seed_wec, seed_imsa, seed_elms, seed_aslms, seed_sro,
               seed_nls, seed_dtm, seed_nascar, seed_wrc, seed_dakar, seed_motogp, seed_tt, seed_kart):
        fn()
    print("data/*.json erstellt")
