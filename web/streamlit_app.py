"""Member 4: Streamlit management dashboard. Run: streamlit run web/streamlit_app.py"""
import pandas as pd
import streamlit as st
from app import tables, reconcile  # same data loading (MySQL, else CSV) as the web app

st.set_page_config(page_title="E-Commerce Data Integration", layout="wide")
st.title("E-Commerce Data Integration Dashboard - ShopSphere")

try:
    t, origin = tables()
except FileNotFoundError:
    st.error("No data yet. Run: python run_pipeline.py --no-db")
    st.stop()
st.caption(f"Data source: {origin}. Revenue excludes cancelled and returned orders.")

df = (t["orders"].merge(t["order_items"][["order_id", "product_id", "quantity"]], on="order_id")
      .merge(t["customers"][["customer_id", "customer_name", "city"]], on="customer_id")
      .merge(t["products"][["product_id", "product_name", "category"]], on="product_id"))
df["order_date"] = pd.to_datetime(df.order_date.astype(str))

st.sidebar.header("Filters")
first, last = df.order_date.min().date(), df.order_date.max().date()
start = st.sidebar.date_input("From date", first)
end = st.sidebar.date_input("To date", last)
df = df[df.order_date.between(pd.Timestamp(start), pd.Timestamp(end))]
for column, label in [("source_system", "Source system"), ("city", "City"),
                      ("category", "Category"), ("order_status", "Order status")]:
    choice = st.sidebar.selectbox(label, ["All"] + sorted(t_value for t_value in df[column].unique()))
    if choice != "All":
        df = df[df[column] == choice]

issues = reconcile(t["orders"], t["payments"], t["deliveries"])
issues = issues[issues.order_id.isin(df.order_id) | (issues.order_id == "")]
sales = df[~df.order_status.isin(["Cancelled", "Returned"])]
a, b, c = st.columns(3)
a.metric("Total orders", f"{len(df):,}")
b.metric("Total revenue (INR)", f"{sales.order_amount.sum():,.0f}")
c.metric("Reconciliation issues", len(issues))

if df.empty:
    st.info("No orders match these filters.")
    st.stop()


def total(frame, by, value="order_amount"):
    return frame.groupby(by)[value].sum()


def status(table, column, missing):
    frame = t[table]
    if table == "payments":  # a successful attempt wins over earlier failures
        frame = frame.assign(rank=frame.payment_status != "Success").sort_values("rank", kind="stable")
    lookup = frame.drop_duplicates("order_id").set_index("order_id")[column]
    return df.order_id.map(lookup).fillna(missing).value_counts()


left, right = st.columns(2)
left.subheader("Website vs Mobile (INR)")
left.bar_chart(total(sales, "source_system"))
right.subheader("Monthly revenue (INR)")
right.line_chart(total(sales.assign(month=sales.order_date.dt.strftime("%Y-%m")), "month"))
left.subheader("Category performance (INR)")
left.bar_chart(total(sales, "category"))
right.subheader("Top 10 products (units)")
right.bar_chart(total(sales, "product_name", "quantity").nlargest(10), horizontal=True)
left.subheader("Payment status (orders)")
left.bar_chart(status("payments", "payment_status", "Missing"))
right.subheader("Delivery status (orders)")
right.bar_chart(status("deliveries", "delivery_status", "No record"))

st.subheader("Top 10 customers by purchase value")
known = sales[sales.customer_id != "UNKNOWN"]
st.dataframe(total(known, ["customer_id", "customer_name"]).nlargest(10).reset_index(), hide_index=True)
st.subheader("Reconciliation issues")
st.dataframe(issues, hide_index=True)
