# Power BI Build Guide — Sales Performance Dashboard

A step-by-step guide to assemble a four-page Power BI report from the CSV data in `data/`.

---

## What you need

- **Power BI Desktop** (Windows). On Mac, use one of:
  - **Power BI Service** in your browser (free) → app.powerbi.com → Workspaces → New report → Get data. Authoring is more limited but works for this project.
  - **Windows VM** via Parallels Desktop, VMware Fusion, or UTM (free).
  - A free **Microsoft 365 Developer** tenant to use Power BI Service with full features.
- The five CSV files in `powerbi/data/`:
  - `fact_sales.csv` (620 rows, the fact table)
  - `dim_date.csv` (365 rows)
  - `dim_rep.csv` (8 rows)
  - `dim_product.csv` (12 rows)
  - `dim_customer.csv` (30 rows)

---

## Phase 1 — Load the data (5 min)

1. Open Power BI Desktop. Click **Get data → Text/CSV**.
2. Import each of the five CSVs one at a time. After each import, click **Transform Data** (not Load) for the **first** file so you land in Power Query.
3. In Power Query, for each table:
   - Confirm column types: keys as **Whole Number**, dates as **Date**, money as **Decimal Number**, text as **Text**, booleans as **True/False**.
   - Rename queries to `fact_sales`, `dim_date`, `dim_rep`, `dim_product`, `dim_customer` (no spaces, lowercase).
4. Click **Close & Apply**.

---

## Phase 2 — Build the data model (5 min)

1. Switch to **Model view** (left sidebar, third icon).
2. Drag relationships:
   - `fact_sales[date_key]` → `dim_date[date_key]`
   - `fact_sales[rep_key]` → `dim_rep[rep_key]`
   - `fact_sales[product_key]` → `dim_product[product_key]`
   - `fact_sales[customer_key]` → `dim_customer[customer_key]`
3. All four relationships should be **many-to-one (∗ → 1)**, single direction (filter flows from dim → fact).
4. Click **dim_date** → in the modeling ribbon click **Mark as date table** → choose `date` column. (Required for time-intelligence measures.)
5. Hide `*_key` columns from the report view (right-click each → Hide in report view) so they don't clutter the field list.

```
Final shape:
        ┌─────────────┐
        │  dim_date   │
        └─────┬───────┘
              │
   ┌──────────┴──────────┐
   │                     │
┌──▼───┐  ┌────────┐  ┌──▼───────┐  ┌─────────────┐
│dim_rep│  │  fact  │  │dim_product│  │dim_customer │
└──────┘  │ _sales │  └──────────┘  └─────────────┘
          └────────┘
```

---

## Phase 3 — Add measures (10 min)

1. In the **Fields pane** right-click → **New table** → enter `_Measures = ROW("dummy", BLANK())`.
2. Open `dax_measures.md` and copy each measure block. Paste into Power BI: **Modeling → New measure**.
3. After creating each one, drag it into the `_Measures` table (or set Home table = `_Measures`).
4. Apply formatting per the table at the bottom of `dax_measures.md`.

You should end up with ~20 measures total.

---

## Phase 4 — Build the four report pages

Add four pages at the bottom of the canvas: **Overview**, **Trends**, **Reps**, **Products & Regions**.

Standard slicers (place at top of every page, sync them):
- `dim_date[year_month]` (slicer style: Tile or Between)
- `dim_rep[region]`
- `dim_product[category]`

Right-click each slicer → **Sync slicers** → check all four pages so filters propagate.

---

### Page 1 — Overview

Layout: 4 KPI cards on top, 2 charts below.

| Visual | Type | Fields | Notes |
| --- | --- | --- | --- |
| Total Revenue | Card | `[Total Revenue]` | Title: "Total Revenue" |
| Total Deals | Card | `[Total Deals]` | |
| Avg Deal Size | Card | `[Avg Deal Size]` | |
| Quota Attainment | Card | `[Quota Attainment %]` | Conditional format → red below 80%, green above 100% |
| Revenue by Month | Line chart | Axis: `dim_date[year_month]`, Values: `[Total Revenue]` | Add a secondary `[Revenue PY]` line for YoY comparison if you have prior-year data later |
| Revenue by Category | Donut | Legend: `dim_product[category]`, Values: `[Total Revenue]` | Show data labels as % of total |

---

### Page 2 — Trends

| Visual | Type | Fields | Notes |
| --- | --- | --- | --- |
| Headline KPIs | 3 Cards | `[Revenue YTD]`, `[Revenue QTD]`, `[Revenue MTD]` | |
| Monthly trend with MoM | Line + Clustered column | Axis: `dim_date[year_month]`, Column: `[Total Revenue]`, Line: `[Revenue MoM %]` | Set MoM line to format 0.0% on secondary axis |
| Quarterly Revenue | Clustered column | Axis: `dim_date[quarter_name]`, Values: `[Total Revenue]` | Sort by quarter_name ascending |
| Day-of-week pattern | Bar | Axis: `dim_date[day_name]`, Values: `[Total Revenue]` | Sort by `dim_date[day_of_week]` |

---

### Page 3 — Reps

| Visual | Type | Fields | Notes |
| --- | --- | --- | --- |
| Top Rep | Card | `[Top Rep]` | |
| Reps Above Quota | Card | `[Reps Above Quota]` | |
| Total Quota | Card | `[Total Quota]` | |
| Rep leaderboard | Table or Matrix | Rows: `dim_rep[rep_name]`, Values: `[Total Revenue]`, `[Total Deals]`, `[Total Quota]`, `[Quota Attainment %]` | Conditional format Quota Attainment % column with data bars; sort desc by Total Revenue |
| Revenue by Rep | Bar chart | Axis: `dim_rep[rep_name]`, Values: `[Total Revenue]` | Color: by `[Attainment Color]` (Format → Data colors → fx → Field value → `[Attainment Color]`) |
| Rep × Product matrix | Matrix | Rows: `dim_rep[rep_name]`, Columns: `dim_product[category]`, Values: `[Total Revenue]` | Conditional format → background color scale |

---

### Page 4 — Products & Regions

| Visual | Type | Fields | Notes |
| --- | --- | --- | --- |
| Best Category | Card | `[Best Category]` | |
| Top Region | Card | `[Top Region]` | |
| Active Customers | Card | `[Active Customers]` | |
| Revenue by region | Map or Treemap | Location: `dim_customer[region]`, Size: `[Total Revenue]` | If using Map, region names will geocode roughly |
| Product detail | Table | Rows: `dim_product[category]`, `dim_product[product_name]`, Values: `[Total Revenue]`, `[Product Rank]` | Sort by Total Revenue desc |
| Top 10 customers | Bar chart | Axis: `dim_customer[customer_name]`, Values: `[Total Revenue]` | In the Filter pane → Top N filter on the visual: Top 10 by `[Total Revenue]` |
| Customer segment mix | Donut | Legend: `dim_customer[segment]`, Values: `[Total Revenue]` | |

---

## Phase 5 — Polish (10 min)

- **Theme:** Home → Themes → choose a built-in theme (or upload a JSON theme). For consistency with the Excel version, use a navy + blue + orange palette.
- **Title each page** with a large text box at the top (font 24, bold).
- **Tooltips:** Right-click each chart → Tooltips → choose a custom tooltip page if you want richer hover content.
- **Bookmarks (optional):** create one bookmark per quarter that filters the data — gives the report "preset views".
- **Mobile layout:** View → Mobile layout → drag visuals into the phone-shaped canvas.

---

## Phase 6 — Save and publish

1. **File → Save as** → `Sales Performance Dashboard.pbix` in `powerbi/`.
2. To share: **Home → Publish** to a Power BI workspace (requires a Power BI account; the free tier works).
3. The published report will be at `app.powerbi.com/groups/<workspace>/reports/<id>`.

---

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Time-intelligence measures (YTD, MoM) return blank | Ensure `dim_date` is **marked as date table** and the relationship to `fact_sales[date_key]` is active |
| Quota Attainment looks wrong at the rep level | Quotas are in `dim_rep`, so always use `[Total Quota]`, not `SUM(dim_rep[quota])` outside a measure context |
| Slicers don't filter all pages | Page 1 — Sync slicers panel (View → Sync slicers) → check both **Sync** and **Visible** for every page |
| `[Top Rep]` shows multiple names | A tie. Add a tiebreaker by changing `TOPN` to `TOPN(1, ..., DESC, [Total Deals], DESC)` |
| Map visual won't render regions | Use the **Filled map** or **Azure Maps** visual; built-in Map can be flaky on regional names. Or switch to a Treemap. |
