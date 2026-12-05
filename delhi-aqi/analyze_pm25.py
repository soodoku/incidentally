# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Summarize daily PM2.5 concentrations and the monitors behind each year."""

import calendar
import csv
from itertools import groupby
from pathlib import Path
from statistics import mean, median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
INK = "#173e42"


def annual_summary():
    with (HERE / "data" / "pm25-daily.csv").open() as f:
        days = list(csv.DictReader(f))
    dates = [r["date"] for r in days]
    if not days or dates != sorted(set(dates)):
        raise ValueError("Expected one row per day in date order")
    for year, group in groupby(days, key=lambda r: int(r["date"][:4])):
        rows = list(group)
        yield dict(
            year=year,
            days_reported=len(rows),
            calendar_days=365 + calendar.isleap(year),
            first_date=rows[0]["date"],
            last_date=rows[-1]["date"],
            mean_pm25_ug_m3=round(
                mean(float(r["pm25_ug_m3"]) for r in rows), 2
            ),
            median_stations=median(int(r["stations_reporting"]) for r in rows),
        )


def draw(years):
    fig, (ax, coverage) = plt.subplots(
        2, 1, figsize=(10, 6), sharex=True, height_ratios=[3, 1]
    )
    fig.subplots_adjust(
        left=0.10, right=0.98, top=0.81, bottom=0.16, hspace=0.42
    )
    fig.text(
        0.10, 0.92, "Fine particles in Delhi’s air", fontsize=24, color=INK
    )
    fig.text(
        0.10, 0.865, "Annual mean PM2.5 concentration (µg/m³)", fontsize=12
    )
    x = [r["year"] for r in years]
    y = [r["mean_pm25_ug_m3"] for r in years]
    complete = [r["days_reported"] == r["calendar_days"] for r in years]
    ax.plot(
        x, [v if full else None for v, full in zip(y, complete)], color=INK
    )
    for yr, v, full in zip(x, y, complete):
        ax.scatter(
            yr,
            v,
            facecolor=INK if full else "white",
            edgecolor=INK,
            s=46,
            linewidth=1.5,
            zorder=3,
        )
    ax.set_ylim(bottom=0)
    coverage.bar(
        x, [r["median_stations"] for r in years], color="#77999b", width=0.66
    )
    coverage.set_title(
        "Median number of stations contributing per day",
        loc="left",
        fontsize=11,
    )
    coverage.set_xticks(sorted(set(x[::2]) | {x[-1]}))
    for panel in (ax, coverage):
        panel.spines[:].set_visible(False)
        panel.tick_params(length=0, pad=6)
        panel.grid(axis="y", color="#dde3e1")
        panel.set_axisbelow(True)
    fig.text(
        0.10,
        0.051,
        "Open circles mark incomplete years. "
        f"Last reading: {years[-1]['last_date']}.   "
        "Source: CPCB monitors via XKDR Forum.",
        fontsize=9,
    )
    fig.savefig(HERE / "pm25-annual.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    years = list(annual_summary())
    with (HERE / "data" / "pm25-annual.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=years[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(years)
    draw(years)
