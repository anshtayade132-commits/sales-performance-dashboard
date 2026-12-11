# Sales Performance Dashboard (ShopKart)

An interactive sales dashboard covering revenue, gross profit, regional, category, channel and product performance,
with five written insights. Built on the synthetic ShopKart data from the companion project
[SQL Case Study: E-commerce Analytics](../sql-case-study-ecommerce-analytics).

> ShopKart is a fictional Indian online retailer and the data is synthetic (fixed random seed), so results are reproducible.

**Live dashboard:** open `index.html` (host it with GitHub Pages for a shareable link). It works offline except that the chart library loads from a CDN.

## Business questions answered
- How fast is revenue growing, and is profit keeping pace?
- Which categories, cities, channels and products drive revenue and profit?
- Where are returns hurting profitability?
- When is demand strongest and weakest?

## Key insights
1. **Growth without margin loss.** Revenue rose 74% in 2025 (INR 9.85M vs 5.65M) while gross margin held near 23% (23.5% to 23.2%).
2. **Revenue is not profit.** Electronics is 33.8% of revenue but 8.2% of gross profit (5.6% margin); Fashion is 28.4% of revenue and 49.5% of profit (40.6% margin).
3. **Fashion returns erode profit.** About 17% of Fashion revenue is returned vs 5% or less elsewhere, roughly INR 0.74M.
4. **Regional mix.** Mumbai and Delhi bring 38.6% of revenue. Pune has the lowest margin (20.8%) at a 12.2% share; Kolkata the highest (26.1%) on the smallest base.
5. **Seasonality.** Q4 delivered 31% of 2025 revenue and February is the trough.

Definitions: revenue and gross profit use completed orders; gross profit = revenue minus cost of goods, before returns.

## Repository structure
```
index.html                      interactive dashboard (data embedded)
data/sales_fact.csv             flat file for Tableau, Power BI or Excel
data/dashboard_data.json        pre-aggregated data behind index.html
data/shopkart.db                source SQLite database
scripts/export_data.py          builds the CSV and JSON from the database
scripts/dashboard_template.html template; scripts/build_dashboard.py embeds the data
docs/tableau_powerbi_guide.md   step-by-step build for Tableau Public and Power BI
```

## Rebuild
```bash
python scripts/export_data.py && python scripts/build_dashboard.py
```

## Deploy
Push to GitHub, then Settings > Pages > deploy from the main branch root. Add the Pages link, and your Tableau Public link if you build one, to your resume and profiles.

## Author
Ansh Tayade | anshtayade132@gmail.com
