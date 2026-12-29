# Delhi’s Air Quality, Year by Year

Delhi’s mean daily Air Quality Index (AQI) fell from 256 in 2016 to 185 in 2020, rose to 209 in 2021, and stood at 201 in 2025. Higher scores mean worse air. The network measuring Delhi’s air also changed. On days with a station count, the median rose from five reporting stations in 2016 to 37 in 2025.

![Mean daily AQI in Delhi by year. Open circles mark the truncated years 2015 and 2026. The series also has 24 missing days within its date range.](annual-aqi.png)

## Forecast for 2026, recorded December 5

I expect Delhi’s annual mean AQI to fall from 200.8 in 2025 to somewhere near the 2020 lockdown year’s 185.1.

A simple forecast gives **193.4 for AQI** and **94.2 µg/m³ for PM2.5**. It keeps each observed 2026 reading and fills each missing day with the value from the same date in 2025. As of December 5, the AQI series covered 339 days. The PM2.5 series covered 307 days, with the last reading on November 8.

| Annual mean | 2020 actual | 2025 actual | 2026 if missing days repeat 2025 |
|---|---:|---:|---:|
| Delhi AQI | 185.1 | 200.8 | 193.4 |
| PM2.5 (µg/m³) | 94.1 | 96.5 | 94.2 |

The case for a drop in AQI is stronger than the case for a return to 185.1. Using December 6–31 from each of the eight years 2018–2025 gives eight possible annual means, all between 189.8 and 194.2. To reach 185.1, the last 26 days would have to average about 240. Even the cleanest of those eight Decembers averaged 305 over those dates. [Daily AQI](data/daily.csv) · [Daily PM2.5](data/pm25-daily.csv)

## Water spraying near air monitors

On October 26, 2025, *The Indian Express* saw water tankers circle the Anand Vihar bus terminal near its air monitor. At R.K. Puram, sprinklers passed the road outside the school that houses the monitor every 15 to 20 minutes. The next day, *The Tribune* also saw spraying close to the Anand Vihar equipment. Municipal Corporation of Delhi officials described the spraying as routine dust control and denied the opposition’s allegation that crews were trying to lower the readings. [The Indian Express, October 27](https://indianexpress.com/article/cities/delhi/sprinklers-continue-rounds-at-monitoring-stations-amid-row-over-air-pollution-in-delhi-10328796/lite/) · [The Tribune, October 28](https://www.tribuneindia.com/news/delhi/delhis-aqi-row-at-anand-vihar-water-sprinklers-circle-air-quality-monitors/)

Wetting a road can temporarily settle dust near a monitor even while people a few streets away breathe dustier air. How much the spraying changed Delhi’s annual AQI or PM2.5 average remains unknown.

## Fine Particles in Delhi’s Air

Delhi’s monitor average for fine particles (PM2.5) was **114.9 µg/m³ in 2018**, **94.1 in 2020**, and **96.5 in 2025**. These are micrograms of particles per cubic meter of air. Fine particles can penetrate deep into the lungs. Tracking their concentration lets us follow the same pollutant even when ozone or another pollutant sets the AQI. [WHO on the health effects of air pollution](https://www.who.int/news/item/25-06-2024-what-are-health-consequences-of-air-pollution-on-populations)

![Delhi’s annual mean PM2.5 in complete years, from 111.6 µg/m³ in 2017 to 96.5 in 2025, with a low of 94.1 in 2020.](pm25-mean-trend.png)

The daily series covers **6,073 dates from January 3, 2009 through November 8, 2026**. A typical reporting day had one qualifying station in 2009 and 37 in 2025. The early readings tell us about the air at those monitors. The series covers every calendar day from 2017 through 2025. [Daily concentrations and station counts](data/pm25-daily.csv) · [Annual means and coverage](data/pm25-annual.csv) · [Chart including partial years and monitor counts](pm25-annual.png)

| Date | Mean PM2.5 (µg/m³) | Qualifying PM2.5 stations | Published city AQI |
|---|---:|---:|---:|
| January 28, 2022 | 103.4 | 37 | 215 |
| February 28, 2022 | 47.2 | 36 | 107 |

The PM2.5 series uses CPCB monitor readings from the **India Air Quality Database, XKDR Forum** (CC BY 4.0, November 24, 2026 export). I used stations listed under Delhi and local calendar days, midnight to midnight Indian Standard Time. A station qualifies for a day if it has at least 18 hourly readings out of 24 and none are negative. Each qualifying station gets equal weight in the daily mean. Each observed day gets equal weight in its year. The AQI bulletin ends its day at 4 p.m. and applies its own reporting rules, so its station count can differ. [XKDR database and license](https://github.com/xKDR/Air-Quality-Database) · [API documentation](https://github.com/xKDR/Air-Quality-Database/blob/main/docs/PUBLIC_API.md)

As a check, the government reported PM2.5 averages of 94 µg/m³ for 2020 and 104 for 2024. The daily monitor series gives 94.1 and 104.3. In 2018 the government reported 113 and this series gives 114.9. The government’s 2025 release marks its particulate-matter figures as covering the period through December 29. [Government comparison](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2210305)

## A Year of Daily Readings

In 2021, the most common 25-point interval was 75–99, with 42 days. At the other end of the distribution, 24 days exceeded 400. All 24 fell in January, November, or December. The bar starting at 400 also includes one day that scored exactly 400. The high readings pulled the mean to 208.6, almost 27 points above the median of 182. [Daily readings](data/daily.csv)

![Distribution of all 365 daily AQI readings in 2021. The median is 182 and the mean is 208.6.](daily-aqi-2021.png)

## What a Daily AQI of 215 Means

Delhi’s AQI is an average across stations. At each station, India’s Central Pollution Control Board (CPCB) gives each pollutant a score on a common scale. The highest score sets that station’s AQI. Delhi then averages the AQIs of the stations that reported. On January 28, 2022, the 4 p.m. bulletin gave Delhi an AQI of **215** (“Poor”) from **35 reporting stations** for the preceding 24 hours. [CPCB calculation note](methodology/how-aqi-is-calculated.pdf) · [January 28 bulletin, p. 4, row 43](methodology/aqi-bulletin-2022-01-28.pdf#page=4) · [Delhi government FAQ](https://aqi.delhi.gov.in/faq)

Consider two hypothetical stations. Fine particles (PM2.5) drive the score at one, ozone at the other. The entries below are pollutant scores in index points.

| Station | Fine particles | Ozone | Nitrogen dioxide | Station AQI |
|---|---:|---:|---:|---:|
| A | 300 | 100 | 50 | 300 |
| B | 100 | 300 | 50 | 300 |

The city reports **300**, the average of the two station AQIs. Averaging each pollutant across stations first would give 200 for fine particles, 200 for ozone, and 50 for nitrogen dioxide. Even the highest of those averages is only **200**. The daily CSV lists prominent pollutants for Delhi. To tell which pollutant drove each neighborhood’s score, you would need the station records.

The order of the calculation also matters over time. CPCB’s written method averages concentrations over 24 hours for most pollutants and eight hours for ozone and carbon monoxide, then converts each average to a score. An independent reconstruction found that published figures more closely tracked scoring the hourly concentrations first and then averaging those scores. The charts here use the figures CPCB published. [CPCB calculation note, item 1](methodology/how-aqi-is-calculated.pdf) · [Reconstruction from hourly readings](https://www.hawakahisab.in/reports/special/CPCB_Formula_Investigation_Public)

## Do Other Countries Calculate AQI the Same Way?

Choosing the worst pollutant is common. What varies is how an index combines pollutants, places, and hours.

| Index | How the published figure is determined |
|---|---|
| Delhi daily AQI | The highest pollutant score sets each station’s AQI. The 4 p.m. city figure averages the reporting stations. [Delhi government FAQ](https://aqi.delhi.gov.in/faq) |
| U.S. daily AQI | For each pollutant, the agency takes the highest eligible monitor concentration in the reporting area over that pollutant’s prescribed time window. The highest resulting pollutant score sets the area’s AQI. A single hotspot can therefore set the area’s score. [U.S. reporting rule, §3.4](methodology/us-daily-aqi.pdf) |
| European Air Quality Index | Each station or map grid cell gets an hourly category based on the worst band reached by any of five pollutants. The map shows where those conditions occurred. [European Environment Agency methodology](https://airindex.eea.europa.eu/AQI/) |
| Canadian Air Quality Health Index | The usual formula combines estimated health risks from fine particles, ozone, and nitrogen dioxide on a 1–10+ scale. Most communities average selected local stations. Wildfire smoke can trigger an hourly fine-particle rule. [Environment and Climate Change Canada methodology](https://www.canada.ca/en/environment-climate-change/services/air-quality-health-index/about.html) |

A high reading at one station can raise a city average while leaving it far below the hotspot’s score. For a comparison of fine-particle pollution across countries, a more direct measure is PM2.5 concentration in the same units over the same time window. [Archived methodology documents and original sources](methodology/)

## What Goes Into a Year

Each day with a reported city AQI gets the same weight in the annual mean.

The series has 4,213 daily readings from May 1, 2015 through December 5, 2026. Both endpoints leave out part of the seasonal cycle. Within that span, the archive lacks a Delhi score on 10 dates in 2015, 12 in 2016 and two in 2017. On May 14, 2015, for example, the board reported a data center problem and gave no score for Delhi. The annual file records the number of reporting days alongside the number of days in the calendar year. [May 14 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20150514.pdf) · [Annual means and coverage](data/annual.csv)

The daily file includes the date, Indian AQI, the board’s air quality category, the prominent pollutants, the number of reporting stations where available, and the source. UrbanEmissions transcribed the 2015–2025 bulletins. JanVayu supplies the January–November 2026 readings. The December 1–5, 2026 readings come directly from the board’s PDFs. A separate Delhi report supplies January 1, 2025, which the national archive skips. [Daily data](data/daily.csv) · [UrbanEmissions archive](https://github.com/urbanemissionsinfo/AQI_bulletins) · [JanVayu archive](https://github.com/JanVayu/JanVayu/blob/6ecd610fcddd21fc0f1e46ce18514694ef5ed5e8/data/bulletin-explorer/delhi.json) · [January 1 report](https://oldwebsite.cpcb.gov.in/uploads/AQM/AQ-NCR-01012025.pdf) · [December 5 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20261205.pdf)

The rounded means for 2018–2025 match all eight annual figures published by India’s Commission for Air Quality Management. Two daily bulletins print a category inconsistent with the numeric score. February 24, 2018 lists 300 as “Very Poor,” and November 15, 2023 lists 398 as “Severe.” The CSV keeps both fields as printed. The chart uses the number. [Official annual means](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2210305) · [2018 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20180224.pdf) · [2023 bulletin](https://oldwebsite.cpcb.gov.in/upload/Downloads/AQI_Bulletin_20231115.pdf)

## Reproduce the Charts

From this folder, run the analysis on the included daily CSV. The AQI script writes the annual AQI table and two charts. The PM2.5 script writes the annual concentration table and both PM2.5 charts. The command uses uv to install Matplotlib.

```sh
uv run analyze.py
uv run analyze_pm25.py
```

To collect the daily data again, run the commands below. Collection requires Python 3.10 or later, curl, and Poppler’s `pdftotext`. Downloads go into `.cache/`. The collector uses fixed archive revisions and defaults to December 5, 2026. To include later bulletins, pass `--through YYYY-MM-DD` to the collector.

```sh
python3 collect.py
uv run analyze.py
```

To refresh the PM2.5 data, run the two commands below from this folder. The collector uses the public demo key in XKDR’s quickstart and checks every quarterly response for truncation. The query ends December 5, 2026. The last qualifying Delhi measurements in the archived results are from November 8.

```sh
python3 collect_pm25.py
uv run analyze_pm25.py
```
