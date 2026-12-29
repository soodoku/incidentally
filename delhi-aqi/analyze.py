# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib==3.10.8"]
# ///
"""Plot annual mean AQI and the distribution of daily readings in 2021."""

import calendar
import csv
from datetime import date
from itertools import groupby
from pathlib import Path
from statistics import mean, median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
INK = "#173e42"
MUTED = "#505f61"


def read_daily():
    with (HERE / "data" / "daily.csv").open() as f:
        readings = sorted(
            (date.fromisoformat(r["date"]), int(r["aqi"]))
            for r in csv.DictReader(f)
        )
    dates = [d for d, _ in readings]
    if len(dates) != len(set(dates)) or not readings:
        raise ValueError("Expected one row per observed day")

    return readings


def annual_means(readings):
    years = []
    for year, group in groupby(readings, key=lambda r: r[0].year):
        days = list(group)
        years.append(
            dict(
                year=year,
                first_observation=days[0][0],
                last_observation=days[-1][0],
                days_reported=len(days),
                calendar_days=365 + calendar.isleap(year),
                mean_aqi=round(mean(value for _, value in days), 3),
            )
        )
    return years


def draw(years):
    fig, ax = plt.subplots(figsize=(10.2, 5.1))
    fig.subplots_adjust(left=0.078, right=0.973, top=0.755, bottom=0.235)
    fig.text(
        0.078,
        0.90,
        "Delhi’s air quality, year by year",
        fontsize=24,
        color=INK,
    )
    fig.text(
        0.078,
        0.826,
        "Mean daily Air Quality Index   ·   Higher is worse",
        color=MUTED,
    )
    x = [r["year"] for r in years]
    y = [r["mean_aqi"] for r in years]
    first = years[0]["first_observation"]
    last = years[-1]["last_observation"]
    partial = set()
    notes = []
    if (first.month, first.day) != (1, 1):
        partial.add(first.year)
        notes.append(f"{first.year} starts {first:%b} {first.day}")
    if (last.month, last.day) != (12, 31):
        partial.add(last.year)
        notes.append(f"{last.year} ends {last:%b} {last.day}")

    ax.plot(
        x, [v if yr not in partial else None for yr, v in zip(x, y)], color=INK
    )
    for yr, value in zip(x, y):
        ax.scatter(
            yr,
            value,
            s=48,
            facecolor="white" if yr in partial else INK,
            edgecolor=INK,
            linewidth=1.6,
            zorder=3,
        )
        ax.annotate(
            f"{value:.0f}",
            (yr, value),
            xytext=(0, 10),
            textcoords="offset points",
            ha="center",
            color=INK,
            fontsize=10,
        )
    ax.set_xticks(x)
    ax.tick_params(axis="both", length=0, pad=8, labelcolor=MUTED)
    ax.margins(x=0.035, y=0.18)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dde3e1", linewidth=0.8)
    ax.spines[:].set_visible(False)
    gaps = (last - first).days + 1 - sum(r["days_reported"] for r in years)
    if notes or gaps:
        label = ""
        if notes:
            label = (
                "Open circles mark truncated years. "
                + " and ".join(notes)
                + "."
            )
        if gaps:
            label += f" Missing days within the series: {gaps}."
        fig.text(
            0.078,
            0.112,
            label.strip(),
            color=MUTED,
            fontsize=10,
        )
    fig.text(
        0.078,
        0.058,
        "Each day has equal weight.  |  Source: CPCB daily bulletins.",
        fontsize=9,
        color=MUTED,
    )
    fig.savefig(HERE / "annual-aqi.png", dpi=160, facecolor="white")
    plt.close(fig)


def draw_distribution(values):
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fig.subplots_adjust(left=0.09, right=0.97, top=0.77, bottom=0.22)
    fig.text(
        0.09, 0.89, "Delhi’s daily air quality in 2021", color=INK, fontsize=22
    )
    fig.text(
        0.09,
        0.82,
        f"{len(values)} days · Each bar spans 25 AQI points",
        color=MUTED,
    )
    ax.hist(
        values,
        bins=range(0, 501, 25),
        color="#72999a",
        edgecolor="white",
        linewidth=1,
    )
    for label, value, color, style, align, offset in (
        ("Median", median(values), INK, "-", "right", -5),
        ("Mean", mean(values), "#8d4225", "--", "left", 5),
    ):
        ax.axvline(value, color=color, linestyle=style, linewidth=1.6)
        ax.annotate(
            f"{label} {value:.1f}".removesuffix(".0"),
            xy=(value, 0.95),
            xycoords=("data", "axes fraction"),
            xytext=(offset, 0),
            textcoords="offset points",
            ha=align,
            va="top",
            color=color,
            fontsize=11,
        )
    ax.set(
        xlim=(0, 500),
        xticks=range(0, 501, 50),
        xlabel="Daily Air Quality Index",
        ylabel="Number of days",
    )
    ax.margins(y=0.14)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dde3e1", linewidth=0.8)
    ax.spines[:].set_visible(False)
    ax.tick_params(axis="both", length=0, labelcolor=MUTED)
    fig.text(
        0.09,
        0.045,
        "Source: Central Pollution Control Board daily bulletins, "
        "via UrbanEmissions.",
        color=MUTED,
        fontsize=9,
    )
    fig.savefig(HERE / "daily-aqi-2021.png", dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    readings = read_daily()
    summary = annual_means(readings)
    with (HERE / "data" / "annual.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=summary[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary)
    draw(summary)
    draw_distribution([aqi for day, aqi in readings if day.year == 2021])
