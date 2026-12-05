"""Collect Delhi PM2.5 concentrations and average across reporting stations."""

import csv
import io
import math
import subprocess
from collections import defaultdict
from datetime import date, timedelta
from email.parser import Parser
from pathlib import Path
from statistics import mean
from tempfile import NamedTemporaryFile
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent
END = date(2026, 12, 5)
URL = "https://airquality.xkdr.org/v1/measurements"
# XKDR publishes this shared demo key in its quickstart notebook.
DEMO_KEY = "aqi_demo_wbf92Qx21zX-Wa_Tg8Dx1nXe"


def fetch_quarter(start, end):
    params = urlencode(
        dict(
            city="Delhi",
            source="cpcb_caaqm",
            parameter="PM2.5",
            agg="daily",
            format="csv",
            start=start,
            end=end,
        )
    )
    with NamedTemporaryFile() as headers:
        payload = subprocess.check_output(
            [
                "curl",
                "-fsSL",
                "--retry",
                "3",
                "--compressed",
                "--max-time",
                "90",
                "-H",
                f"Authorization: Bearer {DEMO_KEY}",
                "-D",
                headers.name,
                f"{URL}?{params}",
            ]
        )
        # Redirects and proxies can prepend headers from an earlier response.
        final = Path(headers.name).read_text().strip().split("\n\n")[-1]
    meta = Parser().parsestr(final.split("\n", 1)[1])
    if meta.get("X-Truncated", "").lower() != "false":
        raise ValueError(f"Missing or truncated response for {start}")
    rows = list(csv.DictReader(io.StringIO(payload.decode())))
    if len(rows) != int(meta["X-Row-Count"]):
        raise ValueError(f"Incomplete download for {start}")
    return rows


def collect():
    readings = defaultdict(dict)
    for year in range(2009, END.year + 1):
        for month in (1, 4, 7, 10):
            start = date(year, month, 1)
            next_quarter = (
                date(year + 1, 1, 1)
                if month == 10
                else date(year, month + 3, 1)
            )
            if start > END:
                break
            end = min(next_quarter - timedelta(days=1), END)
            for row in fetch_quarter(start, end):
                day = date.fromisoformat(row["period_start"][:10])
                if (
                    row["unit"] != "µg/m³"
                    or row["parameter_name"] != "PM2.5"
                    or not start <= day <= end
                ):
                    raise ValueError(f"Unexpected measurement: {row}")
                hours = int(row["n"])
                if not 1 <= hours <= 24:
                    raise ValueError(f"Unexpected number of hours: {row}")
                value = float(row["mean"])
                if (
                    hours < 18
                    or float(row["min"]) < 0
                    or not math.isfinite(value)
                ):
                    continue
                if row["station_id"] in readings[day]:
                    raise ValueError(f"Duplicate station on {day}: {row}")
                readings[day][row["station_id"]] = value
        print(
            f"{year}: {sum(d.year == year for d in readings)} days", flush=True
        )
    return readings


if __name__ == "__main__":
    days = collect()
    if not days:
        raise ValueError("No qualifying PM2.5 readings")
    target = HERE / "data" / "pm25-daily.csv"
    with NamedTemporaryFile(
        mode="w", newline="", dir=target.parent, delete=False
    ) as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["date", "pm25_ug_m3", "stations_reporting"])
        for day, stations in sorted(days.items()):
            writer.writerow(
                [day, round(mean(stations.values()), 3), len(stations)]
            )
    Path(f.name).replace(target)
