"""Shared paths and standardisation helpers (Member 1)."""
import re
from datetime import datetime
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
INCOMING = ROOT / "data" / "incoming"
MAPPING = ROOT / "data" / "mapping"
STAGED = ROOT / "data" / "staged"
CLEANED = ROOT / "data" / "cleaned"
REPORTS = ROOT / "reports"
SOURCES = ["website_orders", "mobile_orders", "customers", "products", "payments", "deliveries"]
# Only explicit formats are accepted, so a date is never silently guessed.
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d-%b-%Y"]


REQUIRED = {
    "website_orders": "website_order_id,customer_id,product_id,order_date,quantity,unit_price,order_status",
    "mobile_orders": "mobile_order_id,customer_mobile,item_code,purchase_date,item_quantity,selling_price,status",
    "customers": "customer_id,customer_name,email,mobile_number,city,registration_date",
    "products": "product_id,product_name,category,brand,unit_price,stock_quantity",
    "payments": "payment_id,order_reference,payment_date,payment_method,payment_amount,payment_status",
    "deliveries": "delivery_id,order_reference,courier_partner,dispatch_date,delivery_date,delivery_status"}


def read_source(name):
    """Read the base file plus any hourly batches: data/incoming/<name>*.csv (later rows are newer)."""
    files = [RAW / f"{name}.csv"] + sorted(INCOMING.glob(f"{name}*.csv"))
    frames = []
    for f in files:
        if not f.exists():
            raise SystemExit(f"ERROR: missing input file {f}")
        frame = pd.read_csv(f, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        expected = REQUIRED[name].split(",")
        missing = [c for c in expected if c not in frame.columns]
        if missing:
            raise SystemExit(f"ERROR: {f.name} is missing columns: {', '.join(missing)}")
        frames.append(frame[expected])
    df = pd.concat(frames, ignore_index=True)
    return df.apply(lambda c: c.str.strip())


def std_date(value):
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(str(value).strip(), fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return ""


def std_mobile(value):
    """Return a 10 digit Indian mobile number, or '' if invalid."""
    d = re.sub(r"\D", "", str(value))
    if len(d) == 12 and d.startswith("91"):
        d = d[2:]
    elif len(d) == 11 and d.startswith("0"):
        d = d[1:]
    return d if len(d) == 10 and d[0] in "6789" else ""


def std_number(value):
    text = re.sub(r"(₹|Rs\.?|INR|,|\s)", "", str(value), flags=re.I)
    try:
        return float(text)
    except ValueError:
        return None


def std_name(value):
    return " ".join(str(value).lower().split())


def save(df, folder, name):
    folder.mkdir(parents=True, exist_ok=True)
    df.to_csv(folder / f"{name}.csv", index=False)
