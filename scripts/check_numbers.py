"""Check the six-bedroom figure on the dashboard against the exported data.

Usage: python scripts/check_numbers.py
Uses only the Python standard library.
"""
import csv
import zipfile
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
CSV_FILE = ROOT / "Sheet 4_Full Data_data.csv"
WORKBOOK = ROOT / "Real Estate Market Analysis Dashboard.twbx"
DAYS = 365  # the workbook joins each listing to one calendar row per day


def listing_prices(path=CSV_FILE):
    """Return one price per listing. The export repeats each listing once per day."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if {r["Bedrooms"] for r in rows} != {"6"}:
        raise ValueError("expected only six-bedroom rows")
    prices = []
    for price, count in Counter(int(r["Price"]) for r in rows).items():
        if count % DAYS:
            raise ValueError(f"price {price} has {count} rows, not a multiple of {DAYS}")
        prices += [price] * (count // DAYS)
    return sorted(prices)


def has_extract(path=WORKBOOK):
    """True when the workbook carries its own copy of the data."""
    with zipfile.ZipFile(path) as z:
        return any(n.endswith(".hyper") for n in z.namelist())


def main():
    prices = listing_prices()
    print(f"Six-bedroom listings: {len(prices)}, prices {prices}")
    print(f"Average price: {mean(prices):.1f}")
    print(f"Without the dearest: {mean(prices[:-1]):.1f}")
    print(f"Without the cheapest: {mean(prices[1:]):.1f}")
    print(f"Workbook contains its data: {'yes' if has_extract() else 'no'}")


if __name__ == "__main__":
    main()
