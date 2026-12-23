"""Member 1, Stage 01: source data profiling report."""
import pandas as pd
from common import SOURCES, REPORTS, read_source

KEYS = dict(website_orders="website_order_id", mobile_orders="mobile_order_id", customers="customer_id",
            products="product_id", payments="payment_id", deliveries="delivery_id")


def inferred(col):
    values = col[col != ""]
    if pd.to_numeric(values, errors="coerce").notna().all():
        return "numeric"
    if "date" in col.name:
        return "date (text)"
    return "text"


lines = ["# Source Data Profiling Report", ""]
for name in SOURCES:
    df = read_source(name)
    lines += [f"## {name}", f"- Records: {len(df)}", f"- Columns: {len(df.columns)}",
              f"- Exact duplicate rows: {df.duplicated().sum()}",
              f"- Duplicate `{KEYS[name]}` values: {df[KEYS[name]].duplicated().sum()}", "",
              "| Column | Type | Missing | Distinct |", "|---|---|---|---|"]
    lines += [f"| {c} | {inferred(df[c])} | {(df[c] == '').sum()} | {df[c].nunique()} |" for c in df.columns] + [""]
lines += ["## Website vs mobile structure", "| Meaning | Website | Mobile |", "|---|---|---|"]
lines += [f"| {a} | {b} | {c} |" for a, b, c in [
    ("Order id", "website_order_id", "mobile_order_id"), ("Customer", "customer_id", "customer_mobile"),
    ("Product", "product_id", "item_code"), ("Date", "order_date", "purchase_date"),
    ("Quantity", "quantity", "item_quantity"), ("Price", "unit_price", "selling_price"),
    ("Status", "order_status", "status")]]
lines += ["", "## Common business keys",
          "- customer_id and mobile_number (customer)", "- product_id, via item_code mapping (product)",
          "- order_reference to website/mobile order id (payments, deliveries)"]
REPORTS.mkdir(exist_ok=True)
(REPORTS / "01_source_profiling_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Profiling report created")
