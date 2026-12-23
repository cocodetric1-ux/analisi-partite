#!/usr/bin/env python3
"""Scarica al massimo due volte a settimana i CSV correnti da Football-Data.co.uk."""
import csv
import datetime as dt
import io
import json
import urllib.request
from pathlib import Path

LEAGUES = {
    "E0": "Premier League",
    "E1": "Championship",
    "E2": "League One",
    "E3": "League Two",
    "EC": "National League",
    "I1": "Serie A",
    "SP1": "La Liga",
    "D1": "Bundesliga",
    "F1": "Ligue 1",
    "N1": "Eredivisie",
    "P1": "Liga Portugal",
    "T1": "Süper Lig",
}
FIELDS = [
    "Div", "Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "HTR",
    "HS", "AS", "HST", "AST", "HF", "AF", "HC", "AC",
    "HY", "AY", "HR", "AR",
]
BASE = "https://www.football-data.co.uk/mmz4281"
OUT = Path("data/football-data.json")


def season_code(today=None):
    today = today or dt.date.today()
    start = today.year if today.month >= 7 else today.year - 1
    end = start + 1
    return f"{start % 100:02d}{end % 100:02d}"


def clean_key(key):
    return (key or "").replace("\ufeff", "").replace("ï»¿", "").strip()


def valid_match(row):
    required = ("Div", "Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG")
    if not all((row.get(k) or "").strip() for k in required):
        return False
    try:
        date_text = row["Date"].strip()
        fmt = "%d/%m/%Y" if len(date_text.split("/")[-1]) == 4 else "%d/%m/%y"
        dt.datetime.strptime(date_text, fmt)
        float(row["FTHG"])
        float(row["FTAG"])
    except (ValueError, TypeError):
        return False
    return True


def download_league(season, league):
    url = f"{BASE}/{season}/{league}.csv"
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "PersonalFootballStats/1.0 (private-use; light scheduled download)"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read()
        # Football-Data files may contain a UTF-8 BOM; DictReader handles the normal BOM.
        text = raw.decode("utf-8-sig", errors="replace")
        reader = csv.DictReader(io.StringIO(text))
        if not reader.fieldnames:
            return []
        reader.fieldnames = [clean_key(k) for k in reader.fieldnames]
        result = []
        for original in reader:
            row = {clean_key(k): (v or "").strip() for k, v in original.items() if k is not None}
            if not valid_match(row):
                continue
            result.append({field: row.get(field, "") for field in FIELDS})
        print(f"{league}: {len(result)} partite")
        return result
    except Exception as exc:
        # A missing/unpublished league file is not fatal; other leagues can still update.
        print(f"{league}: non disponibile ({exc})")
        return []


def main():
    season = season_code()
    all_rows = []
    for league in LEAGUES:
        all_rows.extend(download_league(season, league))

    if not all_rows:
        raise SystemExit("Nessun CSV disponibile: archivio precedente lasciato invariato.")

    payload = {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "season": season,
        "source": "Football-Data.co.uk",
        "rows": all_rows,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Salvate {len(all_rows)} partite in {OUT} per la stagione {season}.")


if __name__ == "__main__":
    main()
