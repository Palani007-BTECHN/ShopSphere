"""Member 1, Stage 02: map both order sources into one staged structure."""
import pandas as pd
from common import MAPPING, STAGED, read_source, std_date, std_mobile, std_name, std_number, save

STATUS = {"delivered": "Delivered", "shipped": "Shipped", "in_transit": "Shipped", "placed": "Placed",
          "confirmed": "Placed", "cancelled": "Cancelled", "canceled": "Cancelled",
          "returned": "Returned", "rto": "Returned"}
COLS = ["source_order_id", "customer_ref", "product_ref", "order_date", "quantity", "unit_price", "order_status"]


def match_customers():
    """Merge only when mobile matches AND email or name also matches.
    Returns (customers, id_map old->master, mobile->master, ambiguous mobiles)."""
    c = read_source("customers").drop_duplicates("customer_id", keep="last").sort_values("customer_id")
    c["mobile_number"] = c.mobile_number.map(std_mobile)
    c["email"] = c.email.str.lower()
    masters, id_map = [], {}
    for row in c.to_dict("records"):
        same = next((m for m in masters if row["mobile_number"] and m["mobile_number"] == row["mobile_number"]
                     and ((row["email"] and m["email"] == row["email"])
                          or std_name(m["customer_name"]) == std_name(row["customer_name"]))), None)
        if same:
            id_map[row["customer_id"]] = same["customer_id"]
        else:
            masters.append(row)
            id_map[row["customer_id"]] = row["customer_id"]
    masters = pd.DataFrame(masters)
    owned = masters[masters.mobile_number != ""]
    counts = owned.mobile_number.value_counts()
    ambiguous = set(counts[counts > 1].index)
    by_mobile = {m: i for m, i in zip(owned.mobile_number, owned.customer_id) if m not in ambiguous}
    return masters, id_map, by_mobile, ambiguous


def unify():
    customers, id_map, by_mobile, ambiguous = match_customers()
    item_map = dict(pd.read_csv(MAPPING / "product_mapping.csv", dtype=str).values)

    web = read_source("website_orders")
    web.columns = COLS
    web["customer_id"] = web.customer_ref.map(id_map).fillna("")
    web["match_note"] = web.customer_id.map(lambda x: "" if x else "missing_customer")
    web["product_id"] = web.product_ref
    web["source_system"] = "Website"

    mob = read_source("mobile_orders")
    mob.columns = COLS
    mobiles = mob.customer_ref.map(std_mobile)
    mob["customer_id"] = mobiles.map(by_mobile).fillna("")
    mob["match_note"] = ["ambiguous_mobile" if m in ambiguous else "" if m in by_mobile else "missing_customer"
                         for m in mobiles]
    mob["product_id"] = mob.product_ref.map(item_map).fillna("")
    mob["source_system"] = "Mobile App"

    df = pd.concat([web, mob], ignore_index=True)
    prefix = df.source_system.map({"Website": "WEB-", "Mobile App": "MOB-"})
    df.insert(0, "order_id", prefix + df.source_order_id)
    df["order_date"] = df.order_date.map(std_date)
    df["quantity"] = df.quantity.map(std_number)
    df["unit_price"] = df.unit_price.map(std_number)
    df["order_status"] = df.order_status.str.lower().map(STATUS).fillna("Unknown")
    return df, customers


if __name__ == "__main__":
    orders, customers = unify()
    save(orders, STAGED, "unified_orders_staged")
    save(customers, STAGED, "customers_matched")
    print(f"Unified {len(orders)} order rows, {len(customers)} master customers")
