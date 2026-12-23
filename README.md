# E-Commerce Return & Margin Analyzer

An end-to-end data analytics project built to analyze order revenue, shipping costs, return rates, and net profit margins across cities and product categories.

## Dashboard Preview
![Dashboard Preview](dashboard.png)

## Tech Stack
- **Python:** Data generation, cleaning, and SQLite database loading (`pandas`, `sqlite3`)
- **SQL (SQLite):** Data modeling and margin calculation views (`vw_final_margin_data`)
- **Power BI:** Interactive dashboard with KPI cards, cross-filtering, and dynamic slicers

## Key Features
- **4 KPI Cards:** Total Revenue, Total Net Profit, Return Rate %, and Net Margin %
- **Net Profit by Category:** Horizontal bar chart highlighting profit contribution by product category
- **Return Reasons Breakdown:** Donut chart isolating key return drivers (excluding `Not Returned` orders)
- **City Slicer:** Dynamic city-level filtering across all visuals

## Files in This Repository
- `data_prep.py` — Python script to prepare and load data into SQLite
- `schema_and_views.sql` — SQL view calculating revenue, costs, returns, and net profit
- `dashboard.pbix` — Power BI Desktop project file
- `dashboard.png` — Final dashboard snapshot

## Data Note
Built using a combination of synthetic e-commerce data and the Olist Brazilian E-Commerce dataset structure for portfolio demonstration.
