"""Build internet shutdowns by country since 2016 from Access Now's #KeepItOn Shutdown Tracker Optimization
Project (STOP) data: the public Google Sheet linked from https://www.accessnow.org/keepiton-data/, sheet
"Combined (2016-2025)".

Access Now counts a shutdown in every year it is in force, so a block that began in 2009 and is still running
appears once for each year from 2016. Writes data/shutdowns.csv (one row per shutdown per year counted, selected
columns), data/shutdowns-by-country.csv (shutdowns per country and year) and data/shutdowns-by-year.csv
(world totals). Standard library only. Run: python3 scripts/build.py [path/to/combined.csv]
"""
import csv
import io
import re
import sys
import urllib.request
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHEET = ("https://docs.google.com/spreadsheets/d/1DvPAuHNLp5BXGb0nnZDGNoiIwEeu2ogdXEIDvT4Hyfk/export"
         "?format=csv&gid=1484157943")
REGIONS = {"APAC": "Asia-Pacific", "MENA": "Middle East and North Africa", "Africa": "Sub-Saharan Africa",
           "EECA": "Eastern Europe and Central Asia", "LAC": "Latin America and the Caribbean",
           "Europe": "Europe", "North America": "North America"}
PLATFORMS = ["facebook", "twitter", "whatsapp", "instagram", "telegram"]
# output column -> source column
COLS = {
    "year": "count_year", "start_date": "start_date", "start_date_type": "start_date_type",
    "end_date": "end_date", "duration_days": "duration", "status": "shutdown_status",
    "country": "country", "region": "region", "area": "area_name", "geo_scope": "geo_scope",
    "shutdown_type": "shutdown_type", "network": "affected_network", "extent": "shutdown_extent",
    "ordered_by": "ordered_by", "actual_cause": "actual_cause", "gov_justification": "gov_justification",
    "election": "election", "violence": "violence",
    **{f"{p}_affected": f"{p}_affected" for p in PLATFORMS},
    "other_services_affected": "other_affected", "sms_affected": "sms_affected",
    "phone_calls_affected": "phonecall_affected", "description": "event", "sources": "info_source_link",
}


def iso(d):
    """M/D/YYYY to YYYY-MM-DD. A few end dates carry a note ("4/1/2018 upon CAF visit", "April/2017 ..."):
    keep the date part, or the month as YYYY-MM-01 for a month-only date."""
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", d.strip())
    if m:
        return datetime(int(m[3]), int(m[1]), int(m[2])).date().isoformat()
    m = re.match(r"([A-Za-z]+)/(\d{4})", d.strip())
    if m:
        return datetime.strptime(f"1 {m[1]} {m[2]}", "%d %B %Y").date().isoformat()
    assert not d.strip(), d
    return ""


def main():
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        req = urllib.request.Request(SHEET, headers={"User-Agent": "datahub-commons/1.0 (+https://github.com/datasets)"})
        text = urllib.request.urlopen(req, timeout=120).read().decode("utf-8")
    src = [r for r in csv.DictReader(io.StringIO(text)) if r["count_year"].strip()]
    assert len(src) > 2000, len(src)
    rows = []
    for r in src:
        out = {k: r[v].strip() for k, v in COLS.items()}
        out["year"] = str(int(float(out["year"])))
        out["start_date"], out["end_date"] = iso(out["start_date"]), iso(out["end_date"])
        out["region"] = REGIONS[out["region"]]
        out["gov_justification"] = out["gov_justification"].replace("School Exams", "School exams")
        # Duration in days; a handful of free-text values ("2 hours", "Curfew Style") are left blank
        d = out["duration_days"]
        out["duration_days"] = f"{float(d):g}" if re.fullmatch(r"\d+(\.\d+)?", d) else ""
        rows.append(out)
    rows.sort(key=lambda r: (r["year"], r["start_date"], r["country"], r["area"]))
    by_country, by_year = defaultdict(int), defaultdict(lambda: {"shutdowns": 0, "countries": set(), "full": 0})
    for r in rows:
        countries = [c.strip() for c in r["country"].split(";")]
        for c in countries:
            by_country[(c, r["year"])] += 1
        y = by_year[r["year"]]
        y["shutdowns"] += 1
        y["countries"].update(countries)
        y["full"] += "Full network" in r["extent"]
    with open(ROOT / "data" / "shutdowns.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(COLS), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with open(ROOT / "data" / "shutdowns-by-country.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "year", "shutdowns"])
        w.writerows([c, y, n] for (c, y), n in sorted(by_country.items()))
    with open(ROOT / "data" / "shutdowns-by-year.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "shutdowns", "countries", "full_network_shutdowns"])
        w.writerows([y, v["shutdowns"], len(v["countries"]), v["full"]] for y, v in sorted(by_year.items()))
    print(f"{len(rows)} shutdown-years, {len(by_country)} country-years, {len(by_year)} years")


if __name__ == "__main__":
    main()
