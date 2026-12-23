"""Member 4, Stage 06: order reconciliation engine."""
import pandas as pd
from common import CLEANED, REPORTS, save

RULES = {"ORDER_WITHOUT_PAYMENT": "High", "PAYMENT_WITHOUT_ORDER": "High", "AMOUNT_MISMATCH": "High",
         "CANCELLED_BUT_PAID": "Critical", "PAID_NO_DELIVERY_RECORD": "Medium", "CANCELLED_BUT_DELIVERED": "Critical"}


def load(name):
    return pd.read_csv(CLEANED / f"{name}.csv", keep_default_na=False)


def reconcile(orders, payments, deliveries):
    issues = []

    def add(kind, order_id, expected, actual, detail):
        issues.append(dict(issue_type=kind, severity=RULES[kind], order_id=order_id,
                           expected_amount=expected, actual_amount=actual, detail=detail))

    paid = payments[payments.payment_status == "Success"].groupby("order_id").payment_amount.sum()
    has_payment, has_delivery = set(payments.order_id), set(deliveries.order_id)
    delivered = set(deliveries[deliveries.delivery_status == "Delivered"].order_id)
    for o in orders.itertuples():
        amount, got = o.order_amount, paid.get(o.order_id, 0)
        cancelled = o.order_status == "Cancelled"
        if o.order_id not in has_payment:
            add("ORDER_WITHOUT_PAYMENT", o.order_id, amount, 0, f"Status {o.order_status}")
        if cancelled and got > 0:
            add("CANCELLED_BUT_PAID", o.order_id, 0, got, "Refund required")
        if not cancelled and got > 0:
            if abs(got - amount) > 0.01:
                add("AMOUNT_MISMATCH", o.order_id, amount, got, f"Difference {got - amount:+.2f}")
            if o.order_id not in has_delivery:
                add("PAID_NO_DELIVERY_RECORD", o.order_id, amount, got, f"Status {o.order_status}")
        if cancelled and o.order_id in delivered:
            add("CANCELLED_BUT_DELIVERED", o.order_id, amount, got, "Check courier and order status")
    for p in payments[payments.order_id == ""].itertuples():
        add("PAYMENT_WITHOUT_ORDER", "", 0, p.payment_amount, f"{p.payment_id} refers to {p.order_reference}")
    return pd.DataFrame(issues, columns=["issue_type", "severity", "order_id", "expected_amount", "actual_amount", "detail"])


if __name__ == "__main__":
    result = reconcile(load("orders"), load("payments"), load("deliveries"))
    save(result, REPORTS, "reconciliation_issues")
    counts = result.issue_type.value_counts()
    text = "# Order Reconciliation Report\n\n| Issue | Severity | Count |\n|---|---|---|\n"
    text += "".join(f"| {k} | {v} | {counts.get(k, 0)} |\n" for k, v in RULES.items())
    text += f"\nTotal issues: {len(result)}. Details: `reconciliation_issues.csv`.\n"
    (REPORTS / "03_reconciliation_report.md").write_text(text, encoding="utf-8")
    print(f"Reconciliation: {len(result)} issues")
