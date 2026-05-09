"""
Generate star-schema CSV data for the Sales Performance Power BI dashboard.

Outputs (written to powerbi/data/):
  - fact_sales.csv       (one row per deal)
  - dim_date.csv         (one row per calendar date)
  - dim_rep.csv          (one row per sales rep)
  - dim_product.csv      (one row per product)
  - dim_customer.csv     (one row per customer)

Run from repo root:
    python powerbi/scripts/generate_data.py
"""
from __future__ import annotations
import csv
import os
import random
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

# ---------------------------------------------------------------------------
# Output paths
# ---------------------------------------------------------------------------
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # powerbi/
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Reference data
# ---------------------------------------------------------------------------
@dataclass
class Rep:
    key: int
    name: str
    region: str
    quota: int
    hire_date: date

@dataclass
class Product:
    key: int
    name: str
    category: str
    list_price: int

@dataclass
class Customer:
    key: int
    name: str
    region: str
    segment: str

REPS = [
    Rep(1, "Alicia Mendoza",  "North America", 1_400_000, date(2022, 3, 14)),
    Rep(2, "Brandon Cole",    "North America", 1_200_000, date(2023, 7, 10)),
    Rep(3, "Chen Wei",        "APAC",          1_100_000, date(2021, 11, 2)),
    Rep(4, "Diana Okafor",    "EMEA",          1_300_000, date(2020, 6, 22)),
    Rep(5, "Erik Lindqvist",  "EMEA",          1_250_000, date(2019, 4, 1)),
    Rep(6, "Felix Romero",    "LATAM",           950_000, date(2024, 1, 15)),
    Rep(7, "Grace Tanaka",    "APAC",          1_050_000, date(2022, 9, 30)),
    Rep(8, "Henry Patel",     "North America", 1_350_000, date(2021, 2, 8)),
]

PRODUCTS = [
    Product(101, "Atlas CRM Pro",         "Software",      12_000),
    Product(102, "Atlas Analytics",       "Software",       8_500),
    Product(103, "Atlas Automate",        "Software",       6_400),
    Product(104, "EdgeBox Server",        "Hardware",      18_000),
    Product(105, "EdgeBox Compact",       "Hardware",       9_800),
    Product(106, "EdgeBox Sensor Kit",    "Hardware",       3_200),
    Product(107, "Implementation",        "Services",      22_000),
    Product(108, "Premium Support",       "Services",       7_500),
    Product(109, "Training Bootcamp",     "Services",       4_200),
    Product(110, "Cloud Tier - Starter",  "Subscriptions",  2_400),
    Product(111, "Cloud Tier - Growth",   "Subscriptions",  6_000),
    Product(112, "Cloud Tier - Scale",    "Subscriptions", 14_500),
]

CUSTOMER_NAMES = [
    "Northwind Logistics", "Globex Industries", "Acme Healthcare", "Initech Systems",
    "Stark Manufacturing", "Wayne Enterprises", "Cyberdyne Robotics", "Umbrella Bio",
    "Soylent Foods", "Tyrell Group", "Pied Piper Tech", "Hooli Networks",
    "Massive Dynamic", "Vandelay Imports", "Dunder Mifflin", "Oceanic Air",
    "Wonka Confections", "Gringotts Finance", "Cogswell Cogs", "Spacely Sprockets",
    "Black Mesa Research", "Aperture Labs", "Nakatomi Trading", "Vault-Tec Energy",
    "Rekall Travel", "Weyland-Yutani", "Buy n Large", "Krusty Krab Holdings",
    "Planet Express", "Monsters Inc.",
]
SEGMENTS = ["Enterprise", "Mid-Market", "SMB"]
REGIONS = ["North America", "EMEA", "APAC", "LATAM"]

CUSTOMERS = []
for i, name in enumerate(CUSTOMER_NAMES):
    CUSTOMERS.append(Customer(
        key=200 + i,
        name=name,
        region=REGIONS[i % 4],
        segment=SEGMENTS[i % 3],
    ))

# ---------------------------------------------------------------------------
# Date dimension
# ---------------------------------------------------------------------------
START = date(2025, 5, 1)
END   = date(2026, 4, 30)

QUARTER_NAMES = {1: "Q1", 2: "Q2", 3: "Q3", 4: "Q4"}
MONTH_NAMES = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]
MONTH_SHORT = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
DAY_NAMES   = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

def date_key(d: date) -> int:
    return int(d.strftime("%Y%m%d"))

def quarter(month: int) -> int:
    return (month - 1) // 3 + 1

def write_dim_date():
    path = DATA_DIR / "dim_date.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date_key","date","year","quarter","quarter_name",
                    "month","month_name","month_short","year_month","day_of_month",
                    "day_of_week","day_name","is_weekend"])
        d = START
        while d <= END:
            q = quarter(d.month)
            w.writerow([
                date_key(d),
                d.isoformat(),
                d.year,
                q,
                f"{d.year}-{QUARTER_NAMES[q]}",
                d.month,
                MONTH_NAMES[d.month - 1],
                MONTH_SHORT[d.month - 1],
                d.strftime("%Y-%m"),
                d.day,
                d.weekday() + 1,
                DAY_NAMES[d.weekday()],
                d.weekday() >= 5,
            ])
            d += timedelta(days=1)
    return path

# ---------------------------------------------------------------------------
# Dimension writers
# ---------------------------------------------------------------------------
def write_dim_rep():
    path = DATA_DIR / "dim_rep.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rep_key","rep_name","region","quota","hire_date"])
        for r in REPS:
            w.writerow([r.key, r.name, r.region, r.quota, r.hire_date.isoformat()])
    return path

def write_dim_product():
    path = DATA_DIR / "dim_product.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["product_key","product_name","category","list_price"])
        for p in PRODUCTS:
            w.writerow([p.key, p.name, p.category, p.list_price])
    return path

def write_dim_customer():
    path = DATA_DIR / "dim_customer.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["customer_key","customer_name","region","segment"])
        for c in CUSTOMERS:
            w.writerow([c.key, c.name, c.region, c.segment])
    return path

# ---------------------------------------------------------------------------
# Fact table
# ---------------------------------------------------------------------------
MONTH_FACTOR = {
    (2025, 5): 0.85, (2025, 6): 0.90, (2025, 7): 0.78, (2025, 8): 0.82,
    (2025, 9): 1.05, (2025, 10): 1.15, (2025, 11): 1.25, (2025, 12): 1.40,
    (2026, 1): 0.95, (2026, 2): 1.00, (2026, 3): 1.10, (2026, 4): 1.18,
}
REP_FACTOR = {
    "Alicia Mendoza": 1.20, "Brandon Cole": 1.05, "Chen Wei": 0.92,
    "Diana Okafor": 1.15, "Erik Lindqvist": 0.88, "Felix Romero": 0.78,
    "Grace Tanaka": 1.02, "Henry Patel": 1.25,
}

def write_fact_sales():
    path = DATA_DIR / "fact_sales.csv"
    deal_id = 1001
    rows = 0
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["deal_id","date_key","rep_key","product_key","customer_key",
                    "units","unit_price","revenue"])
        d = START
        while d <= END:
            if d.weekday() < 5:  # Mon-Fri
                n = random.randint(1, 4)
                season = MONTH_FACTOR[(d.year, d.month)]
                for _ in range(n):
                    rep = random.choice(REPS)
                    prod = random.choice(PRODUCTS)
                    cust = random.choice([c for c in CUSTOMERS if c.region == rep.region])
                    units = random.choices([1, 2, 3, 5, 10],
                                           weights=[55, 25, 10, 7, 3])[0]
                    unit_price = round(prod.list_price * random.uniform(0.85, 1.15), 0)
                    if random.random() < 0.15 * season * REP_FACTOR[rep.name]:
                        units *= 2
                    revenue = units * unit_price
                    w.writerow([
                        f"D-{deal_id}",
                        date_key(d),
                        rep.key,
                        prod.key,
                        cust.key,
                        units,
                        int(unit_price),
                        int(revenue),
                    ])
                    deal_id += 1
                    rows += 1
            d += timedelta(days=1)
    return path, rows

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    paths = []
    paths.append(write_dim_date())
    paths.append(write_dim_rep())
    paths.append(write_dim_product())
    paths.append(write_dim_customer())
    fact_path, n = write_fact_sales()
    paths.append(fact_path)

    print("Generated star-schema CSVs:")
    for p in paths:
        size = p.stat().st_size
        print(f"  {p.name:24s}  {size/1024:7.1f} KB")
    print(f"\nfact_sales rows: {n}")
