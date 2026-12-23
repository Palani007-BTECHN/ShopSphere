"""Member 3, Stage 04: incremental load. Only new or changed rows are written (row hash)."""
import hashlib
import sys
import mysql.connector
import pandas as pd
from common import CLEANED, ROOT

sys.path.insert(0, str(ROOT / "config"))
from db_config import DB  # noqa: E402

TABLES = [("Customers", "customers", "customer_id"), ("Products", "products", "product_id"),
          ("Product_Mapping", "product_mapping", "item_code"), ("Orders", "orders", "order_id"),
          ("Order_Items", "order_items", "order_id"), ("Payments", "payments", "payment_id"),
          ("Deliveries", "deliveries", "delivery_id")]


def main():
    try:
        con = mysql.connector.connect(**DB)
    except mysql.connector.Error as error:
        raise SystemExit(f"ERROR: cannot connect to MySQL ({error.msg}). Check DB_USER and DB_PASSWORD, "
                         "or run: python run_pipeline.py --no-db")
    cur = con.cursor()
    schema = (ROOT / "sql" / "01_schema.sql").read_text()
    schema = "\n".join(l for l in schema.splitlines() if not l.startswith("--"))
    for statement in filter(str.strip, schema.split(";")):
        cur.execute(statement)
    for table, file, key in TABLES:
        df = pd.read_csv(CLEANED / f"{file}.csv", dtype=str, keep_default_na=False)
        cur.execute(f"SELECT {key}, row_hash FROM {table}")
        existing = dict(cur.fetchall())
        cols = list(df.columns) + ["row_hash"]
        rows, new, changed = [], 0, 0
        for rec in df.to_dict("records"):
            digest = hashlib.md5("|".join(rec.values()).encode()).hexdigest()
            if existing.get(rec[key]) == digest:
                continue
            new += rec[key] not in existing
            changed += rec[key] in existing
            rows.append([v if v != "" else None for v in rec.values()] + [digest])
        if rows:
            updates = ", ".join(f"{c}=VALUES({c})" for c in cols if c != key)
            cur.executemany(f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join(['%s'] * len(cols))}) "
                            f"ON DUPLICATE KEY UPDATE {updates}", rows)
        unchanged = len(df) - new - changed
        cur.execute("INSERT INTO ETL_Load_Log (table_name,new_rows,changed_rows,unchanged_rows) VALUES (%s,%s,%s,%s)",
                    (table, new, changed, unchanged))
        cur.execute(f"SELECT COUNT(*) FROM {table}")
        total = cur.fetchone()[0]
        print(f"{table:16} new={new:4} changed={changed:3} unchanged={unchanged:4} in_db={total}")
    con.commit()
    con.close()


if __name__ == "__main__":
    main()
