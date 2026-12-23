"""Member 1: create reproducible SAMPLE data with deliberate quality problems.
Skip this step when real client files are placed in data/raw/."""
import random
from datetime import date, timedelta
import pandas as pd
from common import RAW, MAPPING, ROOT, save

R = random.Random(42)
NAMES = ["Aarav Sharma", "Diya Reddy", "Vihaan Rao", "Ananya Iyer", "Arjun Nair", "Sara Khan",
         "Ishaan Gupta", "Meera Pillai", "Rohan Das", "Kavya Menon", "Aditya Verma", "Priya Singh",
         "Karthik Kumar", "Sneha Patil", "Rahul Jain", "Nisha Thomas", "Varun Shetty", "Pooja Bose",
         "Nikhil Joshi", "Lakshmi Devi"]
CITIES = ["Hyderabad", "Bengaluru", "Chennai", "Mumbai", "Pune", "Delhi"]
CATALOG = [("Wireless Headphones", "Electronics", "boAt", 2500), ("Smart Watch", "Electronics", "Noise", 3200),
           ("Power Bank", "Electronics", "Mi", 1400), ("Bluetooth Speaker", "Electronics", "JBL", 2900),
           ("Running Shoes", "Footwear", "Puma", 3500), ("Sandals", "Footwear", "Bata", 900),
           ("Cotton T-Shirt", "Fashion", "H&M", 600), ("Denim Jeans", "Fashion", "Levis", 2200),
           ("Mixer Grinder", "Home", "Prestige", 3800), ("Water Bottle", "Home", "Milton", 450),
           ("Bedsheet Set", "Home", "Bombay Dyeing", 1300), ("Face Wash", "Beauty", "Himalaya", 220),
           ("Sunscreen", "Beauty", "Lakme", 480), ("Backpack", "Accessories", "Wildcraft", 1800),
           ("Sunglasses", "Accessories", "Fastrack", 1100)]

products = [dict(product_id=f"PROD{101+i}", product_name=n, category=c, brand=b, unit_price=p,
                 stock_quantity=R.choice([4, 8, 40, 75, 120])) for i, (n, c, b, p) in enumerate(CATALOG)]
products[0]["stock_quantity"] = 6
mapping = [dict(item_code=f"ITEM{501+i}", product_id=p["product_id"]) for i, p in enumerate(products)]

customers = []
for i, n in enumerate(NAMES * 2):
    name = n if i < 20 else n.split()[0] + " " + NAMES[(i + 7) % 20].split()[1]
    customers.append(dict(customer_id=f"C{i+1:03d}", customer_name=name,
                          email=f"{name.lower().replace(' ', '.')}{i+1}@example.com",
                          mobile_number=str(9000000001 + i * 7919), city=R.choice(CITIES),
                          registration_date=(date(2025, 1, 1) + timedelta(days=i * 9)).isoformat()))
# Same person registered twice (same mobile and email)
customers.append({**customers[0], "customer_id": "C041", "mobile_number": "+91-" + customers[0]["mobile_number"]})
# Two different people sharing one mobile: must NOT be merged
customers.append(dict(customer_id="C042", customer_name="Suresh Babu", email="suresh.babu@example.com",
                      mobile_number=customers[4]["mobile_number"], city="Chennai", registration_date="2025-11-02"))

web, mob, pays, dels = [], [], [], []
WEB_STATUS = {"Delivered": "DELIVERED", "Shipped": "IN_TRANSIT", "Placed": "CONFIRMED",
              "Cancelled": "CANCELED", "Returned": "RTO"}


def add_payment(ref, day, amount, status):
    pays.append(dict(payment_id=f"PAY{len(pays)+1:04d}", order_reference=ref, payment_date=day.isoformat(),
                     payment_method=R.choice(["UPI", "Credit Card", "Debit Card", "Net Banking", "COD"]),
                     payment_amount=amount, payment_status=status))


def add_delivery(ref, day, status):
    done = status in ("Delivered", "Returned")
    dels.append(dict(delivery_id=f"DEL{len(dels)+1:04d}", order_reference=ref,
                     courier_partner=R.choice(["BlueDart", "Delhivery", "Ekart", "DTDC"]),
                     dispatch_date=(day + timedelta(1)).isoformat(),
                     delivery_date=(day + timedelta(4)).isoformat() if done else "", delivery_status=status))


for i in range(300):
    is_web = i < 180
    ref = f"W{1001+i}" if is_web else f"M{5001+i-180}"
    day = date(2026, 7, 1) + timedelta(R.randrange(170))
    cust = R.choice(customers[:40])
    idx = R.choices(range(15), weights=[9, 7, 5, 4, 4, 3, 6, 4, 2, 5, 3, 4, 3, 3, 2])[0]
    qty = R.choice([1, 1, 1, 2, 3])
    price = products[idx]["unit_price"]
    status = R.choices(list(WEB_STATUS), weights=[62, 13, 10, 10, 5])[0]
    if i < 4:  # fixed records for the acceptance tests
        idx, qty, price, cust = 0, 2, 2500, customers[i + 1]
        status = ["Delivered", "Placed", "Cancelled", "Cancelled"][i]
    if is_web:
        web.append(dict(website_order_id=ref, customer_id=cust["customer_id"], product_id=products[idx]["product_id"],
                        order_date=day.isoformat(), quantity=qty, unit_price=price, order_status=status))
    else:
        m = cust["mobile_number"]
        mob.append(dict(mobile_order_id=ref, customer_mobile=R.choice([m, "+91 " + m, "0" + m]),
                        item_code=mapping[idx]["item_code"], purchase_date=day.strftime(R.choice(["%d/%m/%Y", "%d-%b-%Y"])),
                        item_quantity=qty, selling_price=f"Rs. {price}" if i % 9 == 0 else price,
                        status=WEB_STATUS[status]))
    amount = qty * price
    if i == 0:
        add_payment(ref, day, 4500, "Success"); add_delivery(ref, day, "Delivered")
    elif i == 1:
        add_payment(ref, day, amount, "Success")
    elif i == 2:
        add_payment(ref, day, amount, "Success")
    elif i == 3:
        add_payment(ref, day, amount, "Refunded"); add_delivery(ref, day, "Delivered")
    else:
        if status == "Cancelled":
            add_payment(ref, day, amount, R.choices(["Failed", "Refunded", "Success"], [5, 4, 1])[0])
        elif R.random() > 0.04:
            if R.random() < 0.07:
                add_payment(ref, day, amount, "Failed")
            add_payment(ref, day, amount - (100 if R.random() < 0.03 else 0),
                        "Pending" if status == "Placed" and R.random() < 0.4 else "Success")
        if status in ("Delivered", "Returned", "Shipped") and R.random() > 0.05:
            add_delivery(ref, day, {"Shipped": "In Transit"}.get(status, status))

# Deliberate data problems
web += [dict(web[10]), dict(web[25])]
mob += [dict(mob[5])]
web += [dict(website_order_id="W2001", customer_id="", product_id="PROD102", order_date="2026-09-05", quantity=1, unit_price=3200, order_status="Delivered"),
        dict(website_order_id="W2002", customer_id="C009", product_id="PROD999", order_date="2026-09-06", quantity=1, unit_price=500, order_status="Placed"),
        dict(website_order_id="W2003", customer_id="C010", product_id="PROD103", order_date="2026-09-07", quantity=-2, unit_price=1400, order_status="Placed")]
pays += [dict(pays[7]),
         dict(payment_id="PAY9001", order_reference="W9999", payment_date="2026-10-01", payment_method="UPI", payment_amount=999, payment_status="Success"),
         dict(payment_id="PAY9002", order_reference="W1010", payment_date="2026-10-01", payment_method="UPI", payment_amount="abc", payment_status="Failed")]

for name, rows in [("website_orders", web), ("mobile_orders", mob), ("customers", customers),
                   ("products", products), ("payments", pays), ("deliveries", dels)]:
    save(pd.DataFrame(rows), RAW, name)
save(pd.DataFrame(mapping), MAPPING, "product_mapping")
# Hourly batch used to demonstrate incremental loading (1 changed + 1 new order)
save(pd.DataFrame([{**web[1], "order_status": "Shipped"},
                   dict(website_order_id="W3001", customer_id="C007", product_id="PROD105", order_date="2026-12-22",
                        quantity=1, unit_price=3500, order_status="Placed")]),
     ROOT / "data" / "incoming_sample", "website_orders_batch1")
print("Sample data written to data/raw")
