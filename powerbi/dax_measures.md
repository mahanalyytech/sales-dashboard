# DAX Measures — Sales Performance Dashboard

Paste each measure into Power BI: **Modeling tab → New measure**. Put them all in a dedicated table called `_Measures` (right-click in the Fields pane → New table → `_Measures = ROW("dummy", BLANK())`, then move each measure into it).

> **Naming convention:** measures use Title Case with spaces. Columns use snake_case. This makes them visually distinct in the Fields pane.

---

## 1. Core revenue measures

```dax
Total Revenue = SUM ( fact_sales[revenue] )
```

```dax
Total Deals = COUNTROWS ( fact_sales )
```

```dax
Total Units = SUM ( fact_sales[units] )
```

```dax
Avg Deal Size =
DIVIDE (
    [Total Revenue],
    [Total Deals]
)
```

```dax
Avg Unit Price =
AVERAGEX ( fact_sales, fact_sales[unit_price] )
```

---

## 2. Time-intelligence measures

These require `dim_date` to be marked as a date table (Modeling → Mark as date table → date column).

```dax
Revenue PM =                                -- Previous Month
CALCULATE (
    [Total Revenue],
    DATEADD ( dim_date[date], -1, MONTH )
)
```

```dax
Revenue MoM % =
VAR Curr = [Total Revenue]
VAR Prev = [Revenue PM]
RETURN
    DIVIDE ( Curr - Prev, Prev )
```

```dax
Revenue PY =                                -- Previous Year (same period)
CALCULATE (
    [Total Revenue],
    SAMEPERIODLASTYEAR ( dim_date[date] )
)
```

```dax
Revenue YoY % =
DIVIDE (
    [Total Revenue] - [Revenue PY],
    [Revenue PY]
)
```

```dax
Revenue YTD =
TOTALYTD (
    [Total Revenue],
    dim_date[date]
)
```

```dax
Revenue QTD =
TOTALQTD (
    [Total Revenue],
    dim_date[date]
)
```

```dax
Revenue MTD =
TOTALMTD (
    [Total Revenue],
    dim_date[date]
)
```

```dax
Revenue Rolling 3M =
CALCULATE (
    [Total Revenue],
    DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -3, MONTH )
)
```

---

## 3. Quota & rep-performance measures

```dax
Total Quota = SUM ( dim_rep[quota] )
```

```dax
Quota Attainment % =
DIVIDE (
    [Total Revenue],
    [Total Quota]
)
```

```dax
Reps Above Quota =
COUNTROWS (
    FILTER (
        VALUES ( dim_rep[rep_name] ),
        [Total Revenue] >= CALCULATE ( SUM ( dim_rep[quota] ), VALUES ( dim_rep[rep_name] ) )
    )
)
```

```dax
Top Rep =
VAR TopRow =
    TOPN ( 1, VALUES ( dim_rep[rep_name] ), [Total Revenue], DESC )
RETURN
    CONCATENATEX ( TopRow, dim_rep[rep_name] )
```

---

## 4. Ranking & "top N" measures

```dax
Rep Rank =
RANKX (
    ALL ( dim_rep[rep_name] ),
    [Total Revenue],,
    DESC,
    DENSE
)
```

```dax
Product Rank =
RANKX (
    ALL ( dim_product[product_name] ),
    [Total Revenue],,
    DESC,
    DENSE
)
```

```dax
Customer Rank =
RANKX (
    ALL ( dim_customer[customer_name] ),
    [Total Revenue],,
    DESC,
    DENSE
)
```

---

## 5. Conditional / KPI helpers

```dax
Attainment Color =
SWITCH (
    TRUE (),
    [Quota Attainment %] >= 1.5,  "#70AD47",   -- green
    [Quota Attainment %] >= 1.0,  "#5B9BD5",   -- blue
    [Quota Attainment %] >= 0.8,  "#F4B400",   -- amber
                                  "#D9534F"    -- red
)
```

Use this on the "Color saturation" or "Conditional formatting → Format by → Field value" slot of the rep bar chart.

```dax
MoM Arrow =
SWITCH (
    TRUE (),
    [Revenue MoM %] > 0.05,  "▲",
    [Revenue MoM %] < -0.05, "▼",
                             "▬"
)
```

---

## 6. Filter context examples (for cards/headlines)

```dax
Best Category =
VAR T =
    TOPN ( 1, VALUES ( dim_product[category] ), [Total Revenue], DESC )
RETURN
    CONCATENATEX ( T, dim_product[category] )
```

```dax
Top Region =
VAR T =
    TOPN ( 1, VALUES ( dim_rep[region] ), [Total Revenue], DESC )
RETURN
    CONCATENATEX ( T, dim_rep[region] )
```

```dax
Active Customers =
DISTINCTCOUNT ( fact_sales[customer_key] )
```

---

## Quick reference — formatting strings

| Measure                  | Format                       |
| ------------------------ | ---------------------------- |
| Total Revenue, Avg Deal Size, Total Quota, Revenue PM/PY/YTD/QTD/MTD | `$#,##0` |
| Total Deals, Total Units, Active Customers, Rank measures | `#,##0`           |
| Quota Attainment %, Revenue MoM %, Revenue YoY % | `0.0%`                       |

Set these via the **Measure tools** ribbon → Format dropdown.
