"""Member 3: Flask backend. Reads MySQL; falls back to the cleaned CSV files."""
import sys
from datetime import datetime
from pathlib import Path
import pandas as pd
from flask import Flask, jsonify, request, send_from_directory

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "config")]
from db_config import DB  # noqa: E402
from m4_reconcile import load, reconcile  # noqa: E402

app = Flask(__name__)
FILTERS = ["source_system", "city", "category", "order_status"]
TABLES = ["orders", "order_items", "customers", "products", "payments", "deliveries"]


def tables():
    try:
        import mysql.connector
        con = mysql.connector.connect(**DB, database="ShopSphere_Ecommerce_DB")
        cur = con.cursor()
        out = {}
        for name in TABLES:
            cur.execute(f"SELECT * FROM {name.title()}")
            out[name] = pd.DataFrame(cur.fetchall(), columns=[d[0] for d in cur.description])
            for col in out[name].columns:
                if col.endswith(("amount", "price")):
                    out[name][col] = out[name][col].astype(float)
            out[name] = out[name].fillna("")
        con.close()
        return out, "MySQL"
    except Exception as error:
        app.logger.warning("MySQL unavailable, using CSV files: %s", error)
        return {name: load(name) for name in TABLES}, "CSV files"


def filtered():
    t, origin = tables()
    df = (t["orders"].merge(t["order_items"][["order_id", "product_id", "quantity"]], on="order_id")
          .merge(t["customers"][["customer_id", "customer_name", "city"]], on="customer_id")
          .merge(t["products"][["product_id", "product_name", "category"]], on="product_id"))
    df["order_date"] = df.order_date.astype(str)
    options = {f: sorted(df[f].unique()) for f in FILTERS}
    for name in FILTERS:
        if request.args.get(name):
            df = df[df[name] == request.args[name]]
    for arg in ("from", "to"):
        value = request.args.get(arg)
        if value:
            datetime.strptime(value, "%Y-%m-%d")  # ValueError -> HTTP 400
            df = df[df.order_date >= value] if arg == "from" else df[df.order_date <= value]
    return df, t, origin, options


@app.errorhandler(ValueError)
def bad_input(_):
    return jsonify(error="Dates must be YYYY-MM-DD"), 400


@app.errorhandler(FileNotFoundError)
def no_data(_):
    return jsonify(error="No data yet. Run: python run_pipeline.py"), 503


@app.get("/")
def home():
    return send_from_directory(Path(__file__).parent, "index.html")


@app.get("/api/dashboard")
def dashboard():
    df, t, origin, options = filtered()
    sales = df[~df.order_status.isin(["Cancelled", "Returned"])]
    issues = reconcile(t["orders"], t["payments"], t["deliveries"])
    issues = issues[issues.order_id.isin(df.order_id) | (issues.order_id == "")]  # orphan payments always shown

    def total(frame, key, value="order_amount"):
        return [[str(k), float(v)] for k, v in frame.groupby(key)[value].sum().items()]

    def top(key, value):
        return sorted(total(sales[sales.customer_id != "UNKNOWN"] if key == "customer_name" else sales, key, value),
                      key=lambda row: -row[1])[:10]

    def status(table, column, missing):
        frame = t[table]
        if table == "payments":  # a successful attempt wins over earlier failures
            frame = frame.assign(r=frame.payment_status != "Success").sort_values("r", kind="stable")
        lookup = frame.drop_duplicates("order_id").set_index("order_id")[column]
        return [[k, int(v)] for k, v in df.order_id.map(lookup).fillna(missing).value_counts().items()]

    return jsonify(
        origin=origin, options=options,
        kpis={"Total orders": len(df), "Revenue (INR)": float(sales.order_amount.sum()),
              "Reconciliation issues": len(issues)},
        charts={"Website vs Mobile (INR)": total(sales, "source_system"),
                "Monthly revenue (INR)": total(sales.assign(month=sales.order_date.str[:7]), "month"),
                "Category performance (INR)": total(sales, "category"),
                "Top products (units)": top("product_name", "quantity"),
                "Top customers (INR)": top("customer_name", "order_amount"),
                "Payment status (orders)": status("payments", "payment_status", "Missing"),
                "Delivery status (orders)": status("deliveries", "delivery_status", "No record")},
        issues=issues[["issue_type", "severity", "order_id", "detail"]].to_dict("records"))


if __name__ == "__main__":
    app.run(port=5000)
