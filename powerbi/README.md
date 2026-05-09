# Power BI — Sales Performance Dashboard

A Python + Power BI implementation of the same sales analytics as the Excel version, but built on a proper star-schema model with DAX measures.

## Files in this folder

```
powerbi/
├── README.md              ← you are here
├── BUILD_GUIDE.md         ← step-by-step instructions to assemble the .pbix
├── dax_measures.md        ← all DAX measures, ready to paste into Power BI
├── data/
│   ├── fact_sales.csv     (620 rows — one per deal)
│   ├── dim_date.csv       (365 rows — May 2025 → Apr 2026)
│   ├── dim_rep.csv        (8 rows)
│   ├── dim_product.csv    (12 rows)
│   └── dim_customer.csv   (30 rows)
└── scripts/
    └── generate_data.py   ← regenerate the CSVs (seed=42 for reproducibility)
```

## Quick start

1. **(Optional) Regenerate data**
   ```bash
   python3 powerbi/scripts/generate_data.py
   ```
2. **Open Power BI Desktop** and follow `BUILD_GUIDE.md`. End-to-end build time is ~30 min.
3. **Don't have Power BI Desktop?** It's Windows-only. On a Mac use:
   - Power BI Service in your browser → app.powerbi.com (free)
   - A Windows VM (Parallels, UTM, etc.)

## Data model (star schema)

```
              dim_date
                 │
                 ▼
   dim_rep ──► fact_sales ◄── dim_product
                 ▲
                 │
            dim_customer
```

All four relationships are many-to-one with single-direction filtering from dimensions to the fact table. `dim_date` is marked as the date table for time-intelligence DAX.

## Skills demonstrated

- **Python:** dataclasses, csv module, deterministic random data generation, file I/O
- **Data modeling:** dimensional modeling, surrogate keys, conformed dimensions
- **Power BI:** Power Query transforms, relationship management, DAX (basic + time-intelligence + RANKX/TOPN), conditional formatting, slicer sync
- **Reporting:** four-page report design with KPI cards, drill-down matrices, geographic and treemap visuals
