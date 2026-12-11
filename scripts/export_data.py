"""Export dashboard data from the ShopKart SQLite database.

Creates data/sales_fact.csv (flat file for Tableau / Power BI / Excel) and
data/dashboard_data.json (small pre-aggregated cube used by index.html).
Run from the repo root:  python scripts/export_data.py
"""
import csv, json, os, sqlite3
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
con = sqlite3.connect(os.path.join(ROOT, "data", "shopkart.db"))
FACT = """
SELECT o.order_date, strftime('%Y-%m', o.order_date) AS month, strftime('%Y', o.order_date) AS year,
       o.order_id, o.customer_id, c.city, c.acquisition_channel AS channel,
       p.category, p.product_name, oi.quantity,
       ROUND(oi.quantity * oi.unit_price, 2) AS revenue,
       ROUND(oi.quantity * p.unit_cost, 2) AS cost,
       ROUND(oi.quantity * (oi.unit_price - p.unit_cost), 2) AS profit,
       CASE WHEN r.return_id IS NULL THEN 0 ELSE 1 END AS returned
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id AND o.status = 'completed'
JOIN customers c ON c.customer_id = o.customer_id
JOIN products p ON p.product_id = oi.product_id
LEFT JOIN returns r ON r.order_item_id = oi.order_item_id
ORDER BY o.order_date, o.order_id"""
cur = con.execute(FACT)
cols = [d[0] for d in cur.description]
rows = cur.fetchall()
with open(os.path.join(ROOT, "data", "sales_fact.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(cols); w.writerows(rows)
ix = {c: i for i, c in enumerate(cols)}
cube, prod = {}, {}
for r in rows:
    k = (r[ix["month"]], r[ix["city"]], r[ix["category"]], r[ix["channel"]])
    a = cube.setdefault(k, [0, 0, 0, 0, 0])
    a[0] += r[ix["revenue"]]; a[1] += r[ix["profit"]]; a[2] += r[ix["quantity"]]
    a[3] += r[ix["revenue"]] * r[ix["returned"]]; a[4] += 1
    pk = (r[ix["year"]], r[ix["product_name"]], r[ix["category"]])
    b = prod.setdefault(pk, [0, 0])
    b[0] += r[ix["revenue"]]; b[1] += r[ix["profit"]]
data = {"cube": [list(k) + [round(v[0]), round(v[1]), v[2], round(v[3]), v[4]] for k, v in cube.items()],
        "products": [list(k) + [round(v[0]), round(v[1])] for k, v in prod.items()]}
with open(os.path.join(ROOT, "data", "dashboard_data.json"), "w") as f:
    json.dump(data, f, separators=(",", ":"))
print(len(rows), "fact rows;", len(data["cube"]), "cube rows")
