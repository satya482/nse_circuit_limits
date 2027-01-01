"""Archive the MBM magnitude table as YYMM:DDpppp (hundredths of a percent)."""
import argparse
import csv
import json
import re
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import requests
from bs4 import BeautifulSoup

from disclaimer import SEBI_MD_HEADER, SEBI_MD_FOOTER

URL = "https://chartink.com/dashboard/433568"
OUTPUT = Path("chartink/abv10ma.txt")
IST = timezone(timedelta(hours=5, minutes=30))


def markdown(result):
    return (
        SEBI_MD_HEADER
        + "\n# MBM 2.0 (magnitude) - Abv 10MA\n\n"
        + "Use the copy button to copy all months. `312575` means the 31st at 25.75%.\n\n"
        + f"```\n{result}```\n"
        + SEBI_MD_FOOTER
    )


def live_rows():
    # Chartink generates CSV client-side from this table response.
    with requests.Session() as session:
        page = session.get(URL, timeout=30)
        page.raise_for_status()
        html = BeautifulSoup(page.content, "html.parser")
        widgets = json.loads(html.find(attrs={":widgets": True})[":widgets"])
        widget, = [w for w in widgets if w["name"] == "MBM 2.0 (magnitude)"]
        groups = widget["jsondetails"]["groups"]
        response = session.post(
            "https://chartink.com/widget/process",
            headers={"Referer": URL, "X-Requested-With": "XMLHttpRequest",
                     "X-CSRF-TOKEN": html.select_one('meta[name="csrf-token"]')["content"]},
            data={"query": widget["query"], "widget_id": widget["id"], "use_live": 1,
                  "include_etfs": 1, "include_indices": "all",
                  "limit": groups["limit"], "size": groups["size"]},
            timeout=60,
        )
        response.raise_for_status()
        table = response.json(parse_float=Decimal)
    times = table["metaData"][0]["tradeTimes"]
    values = table["groupData"][0]["results"][0]["abv 10ma"]
    return [(datetime.fromtimestamp(t / 1000, IST).date(), v)
            for t, v in zip(times, values, strict=True)]


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            stamp = re.sub(r"(?<=\d)(st|nd|rd|th) ", " ", row["Date"])
            yield datetime.strptime(stamp, "%d %b'%y").date(), row["Abv 10ma"]


def merge(history, rows):
    data = {}
    for line in history.splitlines():
        month, entries = line.split(":")
        for entry in entries.split(","):
            if not re.fullmatch(r"[0-9]{4}:[0-9]{6,7}", month + ":" + entry):
                raise ValueError("Invalid archive entry")
            day = date(2000 + int(month[:2]), int(month[2:]), int(entry[:2]))
            if day in data or int(entry[2:]) > 10000:
                raise ValueError("Invalid archive date or percentage")
            data[day] = int(entry[2:])
    fresh = {}
    for day, value in rows:
        percent = Decimal(str(value))
        if day in fresh or not 0 <= percent <= 100:
            raise ValueError(f"Duplicate day or invalid percentage for {day}")
        fresh[day] = int((percent * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    if not fresh:
        raise ValueError("Empty MBM table")
    data.update(fresh)
    months = {}
    for day in sorted(data, reverse=True):
        months.setdefault(day.strftime("%y%m"), []).append(f"{day.day:02}{data[day]:04}")
    return "".join(f"{month}:{','.join(items)}\n" for month, items in months.items())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", type=Path, help="Use a downloaded Chartink export offline")
    args = parser.parse_args()
    history = OUTPUT.read_text() if OUTPUT.exists() else ""
    result = merge(history, csv_rows(args.csv) if args.csv else live_rows())
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(result, encoding="ascii", newline="\n")
    OUTPUT.with_suffix(".md").write_text(markdown(result), encoding="utf-8", newline="\n")
    print(result, end="")
