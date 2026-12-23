"""Member 2, Stage 03: deduplicate, validate and write cleaned datasets."""
import pandas as pd
from common import CLEANED, REPORTS, read_source, std_date, std_number, save
from m1_integrate import unify

stats, rejected = [], []


def note(check, count):
    stats.append((check, int(count)))


def reject(df, mask, source, key, reason):
    rejected.extend({"source": source, "record_key": k, "reason": reason} for k in df.loc[mask, key])
    note(f"{source}: rejected, {reason}", mask.sum())
    return df[~mask].copy()


def dedupe(df, key, source):
    out = df.drop_duplicates(key, keep="last")   # latest version of a record wins
    note(f"{source}: duplicate rows removed", len(df) - len(out))
    return out.copy()


def main():
    orders, customers = unify()

    products = dedupe(read_source("products"), "product_id", "products")
    products["unit_price"] = products.unit_price.map(std_number)
    products["stock_quantity"] = products.stock_quantity.map(std_number).fillna(0).astype(int)

    orders = dedupe(orders, "order_id", "orders")
    orders = reject(orders, ~orders.product_id.isin(products.product_id), "orders", "order_id", "invalid product reference")
    orders = reject(orders, orders.order_date == "", "orders", "order_id", "invalid date")
    bad_qty = ~((orders.quantity > 0) & (orders.quantity % 1 == 0))
    orders = reject(orders, bad_qty, "orders", "order_id", "invalid quantity")
    no_price = ~(orders.unit_price > 0)
    note("orders: price filled from product master", no_price.sum())

    orders["unit_price"] = pd.to_numeric(
        orders["unit_price"], errors="coerce"
    )

    product_prices = products.set_index("product_id")["unit_price"]

    fallback_prices = pd.to_numeric(
        orders["product_id"].map(product_prices),
        errors="coerce"
    )

    orders["unit_price"] = orders["unit_price"].where(
        orders["unit_price"] > 0,
        fallback_prices
    )
    note("orders: customer missing (kept as UNKNOWN)", (orders.match_note == "missing_customer").sum())
    note("orders: shared mobile, needs manual review", (orders.match_note == "ambiguous_mobile").sum())
    orders.loc[orders.customer_id == "", "customer_id"] = "UNKNOWN"
    orders["quantity"] = orders.quantity.astype(int)
    orders["order_amount"] = (orders.quantity * orders.unit_price).round(2)
    # Same purchase seen in two channels is only flagged, never deleted automatically
    known = orders[orders.customer_id != "UNKNOWN"]
    cross = known.groupby(["customer_id", "product_id", "order_date", "quantity"]).source_system.nunique()
    note("orders: possible cross-channel duplicates to review", (cross > 1).sum())

    unknown = dict(customer_id="UNKNOWN", customer_name="Unknown Customer", email="", mobile_number="",
                   city="Unknown", registration_date="")
    customers["registration_date"] = customers.registration_date.map(std_date)
    customers["city"] = customers.city.str.title().replace("", "Unknown")
    note("customers: duplicate profiles merged", read_source("customers").customer_id.nunique() - len(customers))
    note("customers: invalid or missing mobile", (customers.mobile_number == "").sum())
    customers = pd.concat([customers, pd.DataFrame([unknown])], ignore_index=True)

    lookup = orders.drop_duplicates("source_order_id", keep=False).set_index("source_order_id").order_id

    def child(name, key, dates):
        df = dedupe(read_source(name), key, name)
        for col in dates:
            df[col] = df[col].map(std_date)
        df["order_id"] = df.order_reference.map(lookup).fillna("")
        note(f"{name}: reference has no matching order", (df.order_id == "").sum())
        return df

    payments = child("payments", "payment_id", ["payment_date"])
    payments["payment_amount"] = payments.payment_amount.map(std_number)
    payments = reject(payments, ~(payments.payment_amount > 0), "payments", "payment_id", "invalid amount")
    payments["payment_status"] = payments.payment_status.str.title()
    deliveries = child("deliveries", "delivery_id", ["dispatch_date", "delivery_date"])
    deliveries["delivery_status"] = deliveries.delivery_status.str.title()

    paid = payments[payments.payment_status == "Success"].groupby("order_id").payment_amount.sum()
    live = orders[orders.order_status != "Cancelled"]
    diff = live.order_id.map(paid) - live.order_amount
    note("orders: paid amount differs from order amount", (diff.abs() > 0.01).sum())
    note("orders: without any payment record", (~orders.order_id.isin(payments.order_id)).sum())
    note("orders: without delivery record (not cancelled)", (~live.order_id.isin(deliveries.order_id)).sum())

    items = orders[["order_id", "product_id", "quantity", "unit_price", "order_amount"]].rename(columns={"order_amount": "line_amount"})
    header = orders[["order_id", "source_order_id", "source_system", "customer_id", "order_date", "order_status", "order_amount", "match_note"]]
    mapping = pd.read_csv(CLEANED.parent / "mapping" / "product_mapping.csv", dtype=str)
    for name, df in [("customers", customers), ("products", products), ("orders", header), ("order_items", items),
                     ("payments", payments), ("deliveries", deliveries), ("product_mapping", mapping),
                     ("unified_orders", orders.drop(columns=["customer_ref", "product_ref"]))]:
        save(df, CLEANED, name)
    save(pd.DataFrame(rejected, columns=["source", "record_key", "reason"]), REPORTS, "rejected_records")
    text = "# Data Quality Summary\n\n| Check | Count |\n|---|---|\n" + "".join(f"| {c} | {n} |\n" for c, n in stats)
    (REPORTS / "02_data_quality_summary.md").write_text(text, encoding="utf-8")
    print(f"Cleaned: {len(orders)} orders, {len(payments)} payments, {len(deliveries)} deliveries, {len(rejected)} rejected")


if __name__ == "__main__":
    main()

