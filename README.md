About 310 internet shutdowns were in force in 2025, mostly ordered by governments and armies, nearly four times as many as in 2016, when the count began. About 60 of them had started in earlier years. India led every year until 2024, when Myanmar overtook it: Myanmar had 95 shutdowns in 2025, most of them ordered by its military junta, against India's 65. This dataset lists every internet shutdown, slowdown and platform block that Access Now and its #KeepItOn coalition documented from 2016 to 2025, about 2,100 entries in all (one that runs on is entered again each year), with where it happened, how long it lasted, what was cut and the reason given, plus counts by country and year.

## What stands out

- **Half of India's shutdowns were in Jammu and Kashmir**: about 470 of the 920 Indian shutdowns counted since 2016, and another 75 in Manipur.
- **More countries now do it**: 52 countries had at least one shutdown in 2025, up from 28 in 2016.
- **Exams are a reason too**: about 100 shutdowns in 11 countries, led by Iraq, India and Syria, were imposed to stop cheating in school exams.

## Data

- `data/shutdowns.csv`: one row per shutdown for each year it was in force, 2016 to 2025: dates, country and place, how widely it reached, whether it cut all access or blocked particular platforms (Facebook, WhatsApp, Telegram and others), who ordered it, the cause Access Now identified and the reason the government gave, with source links.
- `data/shutdowns-by-country.csv`: shutdowns per country and year.
- `data/shutdowns-by-year.csv`: shutdowns and countries affected worldwide each year.

Access Now counts a shutdown in every year it is in force, so a block that began earlier and kept running (Iran's ban on Facebook and Twitter since 2009, for example) is counted again each year. Older annual reports can give lower totals than these because shutdowns found later are added to the spreadsheet. A shutdown is a deliberate disruption of internet or mobile access lasting more than an hour, including slowing it down and blocking messaging and social media platforms; the records depend on what reporters, local groups and measurement tools such as OONI could confirm, so countries with less scrutiny may be undercounted. A few shutdowns spanned several countries; the country file counts them in each. Durations are Access Now's own and follow mixed conventions, so treat them as a rough guide; negative values (spreadsheet artefacts) and durations given only as text are left blank. We kept a few quirks as published: one row appears twice (India, Shopian, December 2020) and four end dates fall before their start dates.

## Source and licence

Access Now, [#KeepItOn Shutdown Tracker Optimization Project (STOP)](https://www.accessnow.org/keepiton-data/), public spreadsheet, sheet "Combined (2016-2025)", as updated on 31 March 2026 and retrieved on 20 December 2026 (CSV export, SHA-256 `1b5847f2ba5c66269b11020ec5ee339d370749d30929ee646bac064293cff782`). Access Now publishes the data for anyone to view and download; we found no licence for the spreadsheet itself (Access Now's website licenses its own media material under CC BY 4.0). The records are mostly facts; we selected and renamed columns, converted dates to YYYY-MM-DD, kept durations given as numbers of days, and expanded region codes. We label the package CC-BY-4.0 so attribution travels with it. Please credit Access Now and the #KeepItOn coalition.

## Upkeep

Frozen snapshot of the data Access Now published on 31 March 2026. Access Now adds each year's shutdowns with its annual report, usually between February and May; `python3 scripts/build.py` rebuilds the files from the spreadsheet if the sheet layout is unchanged.
