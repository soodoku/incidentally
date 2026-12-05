# Delhi’s Air Quality, Year by Year

Delhi’s mean daily Air Quality Index (AQI) fell from 256 in 2016 to 185 in 2020, rose to 209 in 2021, and stood at 201 in 2025. Higher scores mean worse air. The network measuring Delhi’s air also changed. On days with a station count, the median rose from five reporting stations in 2016 to 37 in 2025.

![Mean daily AQI in Delhi by year. Open circles mark the partial years 2015 and 2026.](annual-aqi.png)

## A Year of Daily Readings

In 2021, the most common 25-point interval was 75–99, with 42 days. At the other end of the distribution, 24 days exceeded 400. All 24 fell in January, November, or December. The high readings pulled the mean to 208.6, almost 27 points above the median of 182. [Daily readings](data/daily.csv)

![Distribution of all 365 daily AQI readings in 2021. The median is 182 and the mean is 208.6.](daily-aqi-2021.png)

## What Goes Into a Year

India’s Central Pollution Control Board publishes a citywide score for Delhi at 4 p.m. each day, covering the previous 24 hours. Each reported day gets the same weight in the annual mean. It averages index points, which can reflect different pollutants on different days. [First Delhi bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20150501.pdf)

The series has 4,213 daily readings from May 1, 2015 through December 5, 2026. Both endpoints leave out part of the seasonal cycle. The archive lacks a Delhi score on 24 dates, all before 2018. On May 14, 2015, for example, the board reported a data center problem and gave no score for Delhi. The annual file records the number of reporting days alongside the number of days in the calendar year. [May 14 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20150514.pdf) · [Annual means and coverage](data/annual.csv)

The daily file includes the date, Indian AQI, the board’s air quality category, the prominent pollutants, the number of reporting stations where available, and the source. UrbanEmissions transcribed the 2015–2025 bulletins. JanVayu supplies the January–November 2026 readings. The December 1–5, 2026 readings come directly from the board’s PDFs. A separate Delhi report supplies January 1, 2025, which the national archive skips. [Daily data](data/daily.csv) · [UrbanEmissions archive](https://github.com/urbanemissionsinfo/AQI_bulletins) · [JanVayu archive](https://github.com/JanVayu/JanVayu/blob/6ecd610fcddd21fc0f1e46ce18514694ef5ed5e8/data/bulletin-explorer/delhi.json) · [January 1 report](https://oldwebsite.cpcb.gov.in/uploads/AQM/AQ-NCR-01012025.pdf) · [December 5 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20261205.pdf)

The rounded means for 2018–2025 match all eight annual figures published by India’s Commission for Air Quality Management. Two daily bulletins print a category inconsistent with the numeric score. February 24, 2018 lists 300 as “Very Poor,” and November 15, 2023 lists 398 as “Severe.” The CSV keeps both fields as printed. The chart uses the number. [Official annual means](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2210305) · [2018 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20180224.pdf) · [2023 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20231115.pdf)

## Reproduce the Charts

From this folder, run the analysis on the included daily CSV. The script writes the annual CSV and both charts. The command uses uv to install Matplotlib.

```sh
uv run analyze.py
```

To collect the daily data again, run the commands below. Collection requires Python 3.10 or later, curl, and Poppler’s `pdftotext`. Downloads go into `.cache/`. The collector uses fixed archive revisions and defaults to December 5, 2026. To include later bulletins, pass `--through YYYY-MM-DD` to the collector.

```sh
python3 collect.py
uv run analyze.py
```
