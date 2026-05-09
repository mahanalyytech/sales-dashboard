# Sales Performance Dashboard

An interactive Excel dashboard analyzing a trailing 12 months of B2B sales data (May 2025 – Apr 2026) across 8 sales reps, 4 regions, 12 products, and 30 customers.

Every chart, KPI, and ranking in the workbook is driven by Excel formulas pointed at the **Raw Data** tab — change a row of source data and every downstream sheet recalculates.

![Dashboard preview](screenshots/dashboard_preview.png)

## Headline numbers

| Metric              | Value      |
| ------------------- | ---------- |
| Total revenue       | $14.4M     |
| Deals closed        | 620        |
| Avg deal size       | $23,189    |
| Top region          | North America ($4.9M) |
| Best-selling category | Services |

## What's inside

The workbook has six tabs, designed to be read top-down:

1. **Dashboard** — KPI cards and four embedded charts. Open this first.
2. **Revenue Trends** — month-by-month revenue, MoM growth (color-scaled), and a quarterly roll-up.
3. **Sales Reps** — leaderboard with revenue, deal count, quota, and attainment %.
4. **Products** — category-level pie + per-product detail with data bars.
5. **Regions** — regional pie + a top-10 customer ranking computed via `LARGE` / `INDEX` / `MATCH`.
6. **Raw Data** — 620 transactions as a filterable Excel table (`SalesData`).

## Charts at a glance

### Monthly revenue trend
![Monthly revenue](screenshots/monthly_revenue.png)

Strong Q4 seasonality (Nov–Dec spike), summer dip in Jul–Aug, and a recovery into Q1 2026.

### Revenue by category
![Revenue by category](screenshots/revenue_by_category.png)

### Sales rep leaderboard
![Leaderboard](screenshots/sales_rep_leaderboard.png)

Bar color reflects quota attainment: green ≥ 150%, blue ≥ 100%, amber ≥ 80%, red below.

### Revenue by region
![Revenue by region](screenshots/revenue_by_region.png)

## Methodology

- **Data generation.** The 620 transactions are synthetic but seeded for reproducibility (`random.seed(42)`). Per-month seasonality multipliers and per-rep performance factors produce realistic skew. See `build_dashboard.py`.
- **Formulas, not hardcodes.** All KPIs (`SUM`, `AVERAGE`, `COUNTIF`, `SUMIF`, `SUMPRODUCT`, `LARGE`/`INDEX`/`MATCH`) reference the `Raw Data` range. Replace the data, recalculate, and the dashboard updates.
- **Validation.** The workbook was recalculated via LibreOffice with **0 errors across 875 formulas**.

## How to use

1. Open `Sales Performance Dashboard.xlsx` in Excel (or LibreOffice / Google Sheets).
2. To plug in your own data, replace rows in **Raw Data** keeping the same column order:
   `Deal ID | Date | Sales Rep | Region | Category | Product | Customer | Units | Unit Price | Revenue`
3. Update the `Quota` column on the **Sales Reps** sheet if your targets differ.
4. The raw transactions are also exported as CSV at `data/raw_sales_data.csv` for use in BI tools.

## Repository structure

```
.
├── README.md
├── Sales Performance Dashboard.xlsx
├── data/
│   └── raw_sales_data.csv
└── screenshots/
    ├── dashboard_preview.png
    ├── monthly_revenue.png
    ├── revenue_by_category.png
    ├── revenue_by_region.png
    └── sales_rep_leaderboard.png
```

## Tech notes

Built with Python (`openpyxl` for the workbook, `matplotlib` for the README screenshots). Charts inside the workbook itself are native Excel charts, so they're editable and update with the data.
