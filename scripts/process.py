#!/usr/bin/python3
# -*- coding: utf8 -*-

import os
from urllib import request
import datetime
import csv
import pandas as pd


source = "http://www.imf.org/external/np/res/commod/External_Data.xls"
source2 = "https://www.imf.org/-/media/files/research/commodityprices/monthly/external-data.xlsx"
USER_AGENT = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
# The IMF data API (SDMX 3.0, dataflow PCPS) is updated before the workbook: in Dec 2026
# the workbook ended at Aug 2026 (a preliminary month) while the API ran to Nov.
API = "https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.RES/PCPS/+/*?c%5BTIME_PERIOD%5D=ge:{start}"
API_MONTHS = 24  # recent months taken from the API, where it has them


def setup():
    """Creates the directories for archive and data if they don't exist"""
    if not os.path.exists("archive"):
        os.mkdir("archive")
    if not os.path.exists("data"):
        os.mkdir("data")


def retrieve(source, filename):
    """Downloads xls data to archive directory"""
    req = request.Request(source, headers={"User-Agent": USER_AGENT})
    with request.urlopen(req) as resp, open(f"archive/{filename}", "wb") as out:
        out.write(resp.read())


def parse_period(value):
    text = str(value).strip()
    if not text or text.lower() == "nan":
        return None
    if "M" in text:
        year, month = text.split("M", 1)
        try:
            return datetime.date(int(year), int(month), 1)
        except ValueError:
            return None
    try:
        dt = pd.to_datetime(text)
        return datetime.date(dt.year, dt.month, 1)
    except Exception:
        return None


def process_data(input_file, output_file):
    """Gets the data from xls file and puts them in separate csv files for each commodity"""

    header = [
        "Date",
        "All Commodity Price Index",
        "Non-Fuel Price Index",
        "Food and Beverage Price Index",
        "Food Price Index",
        "Beverage Price Index",
        "Industrial Inputs Price Index",
        "Agricultural Raw Materials Index",
        "Metals Price Index",
        "Fuel Energy Index",
        "Crude Oil petroleum",
        "Aluminum",
        "Bananas",
        "Barley",
        "Beef",
        "Coal",
        "Cocoa beans",
        "Coffee Other Mild Arabicas",
        "Coffee Robusta",
        "Rapeseed oil",
        "Copper",
        "Cotton",
        "Fishmeal",
        "Groundnuts peanuts",
        "Hides",
        "China import Iron Ore Fines 62% FE spot",
        "Lamb",
        "Lead",
        "Soft Logs",
        "Hard Logs",
        "Maize corn",
        "Natural Gas - Russian Natural Gas border price in Germany",
        "Natural Gas - Indonesian Liquefied Natural Gas in Japan",
        "Natural Gas - Spot price at the Henry Hub terminal in Louisiana",
        "Nickel",
        "Crude Oil - petroleum-simple average of three spot prices",
        "Crude Oil - petroleum - Dated Brent light blend",
        "Oil Dubai",
        "Crude Oil petroleum - West Texas Intermediate 40 API",
        "Olive Oil",
        "Oranges",
        "Palm oil",
        "Swine - pork",
        "Poultry chicken",
        "Rice",
        "Rubber",
        "Fish salmon",
        "Hard Sawnwood",
        "Soft Sawnwood",
        "Shrimp",
        "Soybean Meal",
        "Soybean Oil",
        "Soybeans",
        "Sugar European import price",
        "Sugar Free Market",
        "Sugar U.S. import price",
        "Sunflower oil",
        "Tea",
        "Tin",
        "Uranium",
        "Wheat",
        "Wool coarse",
        "Wool fine",
        "Zinc",
    ]

    df = pd.read_excel(f"archive/{input_file}", sheet_name=0)
    with open(f"data/{output_file}", "w", newline="") as csv_file:
        csvwriter = csv.writer(csv_file)
        csvwriter.writerow(header)
        for _, row in df.iloc[4:].iterrows():
            parsed_date = parse_period(row.iloc[0])
            if not parsed_date:
                continue
            csv_row = [parsed_date]
            for price in row.iloc[1:]:
                csv_row.append(price)
            csvwriter.writerow(csv_row)


# Columns of commodity-prices_v2.csv and the IMF series behind each: (column, IMF code, data type).
# Picked by code, not position: the IMF workbook gains columns over time (2026 had 96),
# and a positional copy shifted every column after the first.
V2_COLUMNS = [
    ("All Commodity Price Index", "PALLFNF", "Index"),
    ("Non-Fuel Price Index", "PNFUEL", "Index"),
    ("Food and Beverage Price Index", "PFANDB", "Index"),
    ("Food Price Index", "PFOOD", "Index"),
    ("Beverage Price Index", "PBEVE", "Index"),
    ("Industrial Inputs Price Index", "PINDU", "Index"),
    ("Agricultural Raw Materials Index", "PRAWM", "Index"),
    ("Metals Price Index", "PMETA", "Index"),
    ("Fuel Energy Index", "PNRG", "Index"),
    ("Crude Oil petroleum", "POILAPSP", "Index"),
    ("Aluminum", "PALUM", "USD"),
    ("Bananas", "PBANSOP", "USD"),
    ("Barley", "PBARL", "USD"),
    ("Beef", "PBEEF", "USD"),
    ("Coal", "PCOALAU", "USD"),
    ("Cocoa beans", "PCOCO", "USD"),
    ("Coffee Other Mild Arabicas", "PCOFFOTM", "USD"),
    ("Coffee Robusta", "PCOFFROB", "USD"),
    ("Rapeseed oil", "PROIL", "USD"),
    ("Copper", "PCOPP", "USD"),
    ("Cotton", "PCOTTIND", "USD"),
    ("Fishmeal", "PFSHMEAL", "USD"),
    ("Groundnuts peanuts", "PGNUTS", "USD"),
    ("Hides", "PHIDE", "USD"),
    ("China import Iron Ore Fines 62% FE spot", "PIORECR", "USD"),
    ("Lamb", "PLAMB", "USD"),
    ("Lead", "PLEAD", "USD"),
    ("Soft Logs", "PLOGORE", "USD"),
    ("Hard Logs", "PLOGSK", "USD"),
    ("Maize corn", "PMAIZMT", "USD"),
    ("Natural Gas - Netherlands TTF", "PNGASEU", "USD"),
    ("Natural Gas - Indonesian Liquefied Natural Gas in Japan", "PNGASJP", "USD"),
    ("Natural Gas - Spot price at the Henry Hub terminal in Louisiana", "PNGASUS", "USD"),
    ("Nickel", "PNICK", "USD"),
    ("Crude Oil - petroleum-simple average of three spot prices", "POILAPSP", "USD"),
    ("Crude Oil - petroleum - Dated Brent light blend", "POILBRE", "USD"),
    ("Oil Dubai", "POILDUB", "USD"),
    ("Crude Oil petroleum - West Texas Intermediate 40 API", "POILWTI", "USD"),
    ("Olive Oil", "POLVOIL", "USD"),
    ("Oranges", "PORANG", "USD"),
    ("Palm oil", "PPOIL", "USD"),
    ("Swine - pork", "PPORK", "USD"),
    ("Poultry chicken", "PPOULT", "USD"),
    ("Rice", "PRICENPQ", "USD"),
    ("Rubber", "PRUBB", "USD"),
    ("Fish salmon", "PSALM", "USD"),
    ("Hard Sawnwood", "PSAWMAL", "USD"),
    ("Soft Sawnwood", "PSAWORE", "USD"),
    ("Shrimp", "PSHRI", "USD"),
    ("Soybean Meal", "PSMEA", "USD"),
    ("Soybean Oil", "PSOIL", "USD"),
    ("Soybeans", "PSOYB", "USD"),
    ("Sugar Free Market", "PSUGAISA", "USD"),
    ("Sugar US import price", "PSUGAUSA", "USD"),
    ("Sunflower oil", "PSUNO", "USD"),
    ("Tea", "PTEA", "USD"),
    ("Tin", "PTIN", "USD"),
    ("Uranium", "PURAN", "USD"),
    ("Wheat", "PWHEAMT", "USD"),
    ("Wool coarse", "PWOOLC", "USD"),
    ("Wool fine", "PWOOLF", "USD"),
    ("Zinc", "PZINC", "USD"),
]


def process_data_v2(input_file, output_file):
    """Writes the V2_COLUMNS series from the IMF workbook (row 1 codes, row 3 data types)."""
    raw = pd.read_excel(f"archive/{input_file}", sheet_name=0, header=None)
    codes = [str(c).strip() for c in raw.iloc[0]]
    types = [str(t).strip() for t in raw.iloc[2]]
    index = {}
    for i, (code, kind) in enumerate(zip(codes, types)):
        index.setdefault((code, kind), i)
    missing = [(c, k) for _, c, k in V2_COLUMNS if (c, k) not in index]
    if missing:
        raise ValueError(f"IMF workbook lacks series {missing}")
    cols = [index[(c, k)] for _, c, k in V2_COLUMNS]
    rows = []
    for _, row in raw.iloc[4:].iterrows():
        parsed_date = parse_period(row.iloc[0])
        if not parsed_date:
            continue
        values = ["" if pd.isna(row.iloc[i]) else row.iloc[i] for i in cols]
        rows.append([parsed_date] + values)
    if len(rows) < 500:
        raise ValueError(f"only {len(rows)} months in the IMF workbook")
    rows = overlay_api(rows)
    with open(f"data/{output_file}", "w", newline="") as csv_file:
        csvwriter = csv.writer(csv_file)
        csvwriter.writerow(["Date"] + [name for name, _, _ in V2_COLUMNS])
        csvwriter.writerows(rows)


def previous_last_month():
    """Latest month in the committed commodity-prices_v2.csv, or None."""
    try:
        with open("data/commodity-prices_v2.csv", newline="") as f:
            dates = [row[0] for row in csv.reader(f)][1:]
        return datetime.date.fromisoformat(max(dates)) if dates else None
    except (OSError, ValueError):
        return None


def overlay_api(rows):
    """Replaces the last API_MONTHS months with the IMF API's latest figures, and adds newer months.

    API values win where the API has them; workbook values fill the rest. Raises if the
    API can't be read, so a refresh never silently mixes in fewer months than before.
    """
    last = rows[-1][0]
    n = last.year * 12 + last.month - 1 - (API_MONTHS - 1)  # API_MONTHS months up to the workbook's last
    first = datetime.date(n // 12, n % 12 + 1, 1)
    req = request.Request(API.format(start=f"{first:%Y-%m}"), headers={
        "User-Agent": USER_AGENT, "Accept": "application/vnd.sdmx.data+csv;version=1.0.0"})
    with request.urlopen(req, timeout=120) as resp:
        text = resp.read().decode("utf-8")
    api = {}
    for r in csv.DictReader(text.splitlines()):
        if r.get("COUNTRY") != "G001" or r.get("FREQUENCY") != "M" or not r.get("OBS_VALUE"):
            continue
        year, month = r["TIME_PERIOD"].split("-M")
        kind = {"INDEX": "Index", "USD": "USD"}.get(r["DATA_TRANSFORMATION"])
        if kind:
            key = (r["INDICATOR"], kind, datetime.date(int(year), int(month), 1))
            value = float(r["OBS_VALUE"])
            if key in api and api[key] != value:
                raise ValueError(f"IMF API gives two values for {key}: {api[key]} and {value}")
            api[key] = value
    wanted = [(code, kind) for _, code, kind in V2_COLUMNS]
    # A month counts only when the API has nearly every series for it, so a partial
    # response can't add a half-empty month or overwrite a full one with blanks.
    months = sorted({k[2] for k in api if sum((c, t, k[2]) in api for c, t in wanted) >= 0.9 * len(wanted)})
    if not months or months[-1] < last:
        raise ValueError(f"IMF API ends at {months[-1] if months else 'nothing'}, before the workbook's {last}")
    published = previous_last_month()
    if published and months[-1] < published:
        raise ValueError(f"IMF API ends at {months[-1]}, before the published file's {published}")
    by_month = {row[0]: row for row in rows}
    for m in months:
        old = by_month.get(m, [m] + [""] * len(V2_COLUMNS))
        by_month[m] = [m] + [api.get((code, kind, m), old[i + 1]) for i, (_, code, kind) in enumerate(V2_COLUMNS)]
    return [by_month[m] for m in sorted(by_month)]


def process(data_src, archive_file, output_file, parse=process_data, required=False):
    try:
        retrieve(data_src, archive_file)
        parse(archive_file, output_file)
    except Exception as exc:
        print(f"Failed processing {archive_file} from {data_src}: {exc}")
        if required:  # the current file: fail the job so a broken refresh is seen
            raise


if __name__ == "__main__":
    setup()
    process(source, "external-data.xls", "commodity-prices.csv")
    process(source2, "external-data-v2.xlsx", "commodity-prices_v2.csv", process_data_v2, required=True)
