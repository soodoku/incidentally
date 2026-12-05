"""Collect Delhi's daily city AQI from India's 4 p.m. bulletins."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory

HERE = Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com"
HISTORY = (
    f"{RAW}/urbanemissionsinfo/AQI_bulletins/"
    "7795b59c3db79045fe36e52494a95c52713863a3/data/Processed/"
    "AllIndiaBulletinsMaster2025_openrefined.csv"
)
RECENT = (
    f"{RAW}/JanVayu/JanVayu/6ecd610fcddd21fc0f1e46ce18514694ef5ed5e8/"
    "data/bulletin-explorer/delhi.json"
)
BULLETINS = "https://oldwebsite.cpcb.gov.in/upload/Downloads"
SNAPSHOT_END = date(2026, 12, 5)
CATEGORIES = (
    "Good",
    "Satisfactory",
    "Moderate",
    "Poor",
    "Very Poor",
    "Severe",
)
COLUMNS = (
    "date",
    "aqi",
    "category",
    "prominent_pollutant",
    "stations_reporting",
    "source",
)


def fetch(cache, name, url):
    path = cache / name
    if not path.exists():
        with TemporaryDirectory(dir=cache) as work:
            download = Path(work) / name
            subprocess.run(
                ["curl", "-fsSL", "--retry", "2", url, "-o", download],
                check=True,
            )
            download.replace(path)
    return path


def historical_rows(cache):
    path = fetch(cache, "history.csv", HISTORY)
    payload = path.read_bytes()
    # This is Git's blob ID for the pinned CSV, including its object header.
    header = f"blob {len(payload)}\0".encode()
    if hashlib.sha1(header + payload).hexdigest() != (
        "1110aad7353ba559b5b2cc7176e9181fbd2e4211"
    ):
        raise ValueError(f"Incomplete or changed source: {path}")

    with path.open(newline="") as source:
        for row in csv.DictReader(source):
            if row["city"] == "Delhi":
                yield (
                    date.fromisoformat(row["date"]),
                    int(row["aqi"]),
                    row["aqi_category"],
                    row["prominent_pollutant"],
                    int(row["no_stations"]) or None,
                    "UrbanEmissions",
                )


def recent_rows(cache):
    path = fetch(cache, "delhi.json", RECENT)
    archive = json.loads(path.read_text())
    if archive["name"] != "Delhi" or archive["through"] != "2026-11-30":
        raise ValueError("Unexpected city or end date in the JanVayu archive")
    for day, aqi, category, pollutants, stations, _ in archive["daily"]:
        yield (
            date.fromisoformat(day),
            aqi,
            CATEGORIES[category],
            pollutants.replace("|", ", "),
            stations or None,
            "JanVayu",
        )


def bulletin_row(cache, day):
    stamp = day.strftime("%Y%m%d")
    path = fetch(
        cache, f"{stamp}.pdf", f"{BULLETINS}/AQI_Bulletin_{stamp}.pdf"
    )
    result = subprocess.check_output(["pdftotext", "-layout", path, "-"])
    bulletin = result.decode("utf-8")
    header = re.search(r"Air Quality Index on (\w+ \d+, \d{4})", bulletin)
    if not header or datetime.strptime(header[1], "%b %d, %Y").date() != day:
        raise ValueError(f"Wrong or missing bulletin date in {path}")
    rows = re.findall(
        r"^[ \t]*\d+[ \t]+Delhi[ \t]+"
        r"(Good|Satisfactory|Moderate|Poor|Very Poor|Severe)"
        r"[ \t]+(\d+)[ \t]+([^\n]+?)[ \t]+(\d+)/\d+[ \t]*$",
        bulletin,
        flags=re.MULTILINE,
    )
    if len(rows) != 1:
        raise ValueError(
            f"Expected one Delhi row in {path}, found {len(rows)}"
        )
    category, aqi, pollutants, stations = rows[0]
    return day, int(aqi), category, pollutants.strip(), int(stations), "CPCB"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=HERE / ".cache")
    parser.add_argument(
        "--through", type=date.fromisoformat, default=SNAPSHOT_END
    )
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    rows = [*historical_rows(args.cache), *recent_rows(args.cache)]
    # The national archive skips this date. The Delhi/NCR bulletin has it:
    # https://oldwebsite.cpcb.gov.in/uploads/AQM/AQ-NCR-01012025.pdf (p. 1).
    rows.append(
        (date(2025, 1, 1), 328, "Very Poor", "PM10, PM2.5", 37, "CPCB NCR")
    )
    latest = max(row[0] for row in rows)
    if args.through < latest:
        parser.error(f"--through must be on or after {latest}")
    for offset in range(1, (args.through - latest).days + 1):
        rows.append(bulletin_row(args.cache, latest + timedelta(days=offset)))

    if len({row[0] for row in rows}) != len(rows):
        raise ValueError("More than one Delhi observation on the same date")
    if any(
        not isinstance(row[1], int) or not 0 <= row[1] <= 500 for row in rows
    ):
        raise ValueError("Missing or out-of-range AQI")
    out = HERE / "data" / "daily.csv"
    out.parent.mkdir(exist_ok=True)
    with NamedTemporaryFile(
        mode="w", dir=out.parent, delete=False, newline=""
    ) as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(sorted(rows))
    Path(f.name).replace(out)
    print(f"{len(rows):,} Delhi readings written to {out}")


if __name__ == "__main__":
    main()
