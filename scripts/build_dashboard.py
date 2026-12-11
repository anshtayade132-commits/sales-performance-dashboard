"""Embed data/dashboard_data.json into the template and write index.html (works offline and on GitHub Pages)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = open(os.path.join(ROOT, "data", "dashboard_data.json")).read()
tpl = open(os.path.join(ROOT, "scripts", "dashboard_template.html")).read()
open(os.path.join(ROOT, "index.html"), "w").write(tpl.replace("__DATA__", data))
print("index.html written")
