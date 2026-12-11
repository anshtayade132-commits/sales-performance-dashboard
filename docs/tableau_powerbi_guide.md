# Build the same dashboard in Tableau Public or Power BI

Use `data/sales_fact.csv` (one row per completed order line, 12,630 rows). Columns: order_date, month, year, order_id,
customer_id, city, channel, category, product_name, quantity, revenue, cost, profit, returned (1 or 0).

## Layout (same in both tools)
1. Top row: 5 KPI cards (Revenue, Gross profit, Gross margin %, Units, Returned revenue %)
2. Middle: monthly revenue (bars) with gross profit (line); revenue by channel (donut)
3. Lower: revenue and profit by category; revenue by city; top 10 products by profit
4. Right or bottom: 3 to 5 written insights (copy from README)
5. Slicers or filters: Year, Category, City

## Tableau Public (free)
1. Download Tableau Public, connect to Text file, choose `sales_fact.csv`.
2. Create calculated fields:
   - Gross Margin %: `SUM([profit]) / SUM([revenue])`
   - Returned Revenue %: `SUM(IF [returned]=1 THEN [revenue] END) / SUM([revenue])`
3. Build one worksheet per chart (Month on Columns, SUM(revenue) as bars, SUM(profit) as a dual-axis line).
4. Combine worksheets in a Dashboard (size: Automatic), add Year, Category and City filters and apply them to all worksheets.
5. File > Save to Tableau Public, copy the link and paste it into your resume, LinkedIn Featured section and the README.

## Power BI Desktop
1. Get Data > Text/CSV > `sales_fact.csv`. In Power Query set order_date to Date.
2. Add measures (Modeling > New measure):
   - `Revenue = SUM(sales_fact[revenue])`
   - `Gross Profit = SUM(sales_fact[profit])`
   - `Gross Margin % = DIVIDE([Gross Profit], [Revenue])`
   - `Returned Revenue % = DIVIDE(CALCULATE([Revenue], sales_fact[returned] = 1), [Revenue])`
   - `Revenue PY = CALCULATE([Revenue], SAMEPERIODLASTYEAR(sales_fact[order_date]))` (needs a date table) and `YoY Growth % = DIVIDE([Revenue] - [Revenue PY], [Revenue PY])`
3. Build the visuals from the layout above and add slicers for Year, Category and City.
4. Export screenshots (File > Export > PDF) and put them in a `screenshots/` folder in the repo. Power BI Service publishing needs a work account, so screenshots plus the PDF are the standard portfolio approach.
