#!/usr/bin/env python3
"""Baut aus data/*.json eine .ics-Datei pro Serie in calendars/.

Jede JSON-Datei beschreibt eine Serie:
{
  "id": "formel-1", "name": "Formel 1", "short": "F1", "color": "#E10600",
  "tv": "Sky Sport F1 ...", "note": "optionaler Hinweis",
  "events": [
    {"key": "r01", "name": "GP Bahrain", "venue": "Sakhir", "tz": "Asia/Bahrain",
     "sessions": [
        {"key": "fp1", "title": "1. Training", "start": "2027-03-12T14:30", "minutes": 60, "confirmed": false},
        {"key": "tag", "title": "Prolog", "date": "2027-01-09", "days": 1}          # ganztägig
     ]}
  ]
}
Zeiten stehen in Ortszeit der Strecke (tz); in der .ics landen sie als UTC.
UIDs sind stabil (Serie-Event-Session), damit Updates Termine ersetzen statt verdoppeln.
"""
import json
import glob
import os
from datetime import datetime, timedelta, date, timezone
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "calendars")
DOMAIN = "motorsport-kalender"


def esc(text: str) -> str:
    return (text.replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\n", "\\n"))


def fold(line: str) -> str:
    """RFC 5545: Zeilen > 75 Oktette umbrechen."""
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    parts, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        limit = 75 if not parts else 74
        if len(cur) + len(b) > limit:
            parts.append(cur.decode("utf-8"))
            cur = b""
        cur += b
    parts.append(cur.decode("utf-8"))
    return "\r\n ".join(parts)


def utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def build_series(path: str) -> tuple[str, int]:
    with open(path, encoding="utf-8") as f:
        s = json.load(f)
    # Stempel aus dem Feld "updated" der Serie: gleiche Daten -> identische Datei (keine leeren Commits)
    stamp = datetime.fromisoformat(s.get("updated", "2026-12-02")).strftime("%Y%m%dT000000Z")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:-//{DOMAIN}//{s['id']}//DE",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{esc(s['name'])}",
        f"X-WR-CALDESC:{esc(s['name'] + ' – alle Sessions. TV in Deutschland: ' + s['tv'] + ((' ' + s['note']) if s.get('note') else ''))}",
        "X-WR-TIMEZONE:Europe/Berlin",
        f"X-APPLE-CALENDAR-COLOR:{s['color']}",
        "REFRESH-INTERVAL;VALUE=DURATION:PT12H",
        "X-PUBLISHED-TTL:PT12H",
    ]
    count = 0
    for ev in s["events"]:
        tz = ZoneInfo(ev.get("tz", "Europe/Berlin"))
        for se in ev["sessions"]:
            uid = f"{s['id']}-{ev['key']}-{se['key']}@{DOMAIN}"
            confirmed = se.get("confirmed", False)
            title = f"{s['short']} {ev['name']} · {se['title']}"
            desc_parts = []
            if "date" in se:  # ganztägig
                d0 = date.fromisoformat(se["date"])
                d1 = d0 + timedelta(days=se.get("days", 1))
                time_lines = [f"DTSTART;VALUE=DATE:{d0.strftime('%Y%m%d')}",
                              f"DTEND;VALUE=DATE:{d1.strftime('%Y%m%d')}"]
            else:
                start = datetime.fromisoformat(se["start"]).replace(tzinfo=tz)
                end = start + timedelta(minutes=se.get("minutes", 60))
                time_lines = [f"DTSTART:{utc(start)}", f"DTEND:{utc(end)}"]
                if not confirmed:
                    title += " (vorläufig)"
                    desc_parts.append("Uhrzeit vorläufig (geschätzt nach dem Muster der Vorsaison). "
                                      "Wird automatisch aktualisiert, sobald der offizielle Zeitplan erscheint.")
                else:
                    desc_parts.append("Uhrzeit offiziell bestätigt.")
            desc_parts.insert(0, f"TV in Deutschland: {ev.get('tv', s['tv'])}")
            if se.get("note"):
                desc_parts.append(se["note"])
            if ev.get("note"):
                desc_parts.append(ev["note"])
            lines += [
                "BEGIN:VEVENT",
                f"UID:{uid}",
                f"DTSTAMP:{stamp}",
                *time_lines,
                f"SUMMARY:{esc(title)}",
                f"LOCATION:{esc(ev.get('venue', ''))}",
                f"DESCRIPTION:{esc(chr(10).join(desc_parts))}",
                "TRANSP:TRANSPARENT",
                "END:VEVENT",
            ]
            count += 1
    lines.append("END:VCALENDAR")
    body = "\r\n".join(fold(l) for l in lines) + "\r\n"
    out = os.path.join(OUT, f"{s['id']}.ics")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(body)
    return s["id"], count


def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for path in sorted(glob.glob(os.path.join(DATA, "*.json"))):
        sid, n = build_series(path)
        total += n
        print(f"{sid:28s} {n:4d} Termine")
    print(f"{'GESAMT':28s} {total:4d} Termine")


if __name__ == "__main__":
    main()
