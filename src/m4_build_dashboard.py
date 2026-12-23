"""Member 4, Stage 07: Excel dashboard with drop-down filters (formula driven)."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from common import CLEANED, ROOT
from m4_reconcile import load, reconcile

orders, items, customers, products, payments, deliveries = [load(n) for n in
    ["orders", "order_items", "customers", "products", "payments", "deliveries"]]
issues = reconcile(orders, payments, deliveries)

data = orders.merge(items, on="order_id").merge(customers[["customer_id", "customer_name", "city"]], on="customer_id")
data = data.merge(products[["product_id", "product_name", "category"]], on="product_id")
# One status per order: a successful attempt outranks refunded, pending and failed
rank = {"Success": 0, "Refunded": 1, "Pending": 2, "Failed": 3}
best = payments.assign(r=payments.payment_status.map(rank)).sort_values("r").drop_duplicates("order_id").set_index("order_id")
data["payment_status"] = data.order_id.map(best.payment_status).fillna("Missing")
data["delivery_status"] = data.order_id.map(deliveries.drop_duplicates("order_id", keep="last").set_index("order_id").delivery_status).fillna("No record")
data["revenue"] = data.line_amount.where(~data.order_status.isin(["Cancelled", "Returned"]), 0)
data["units"] = data.quantity.where(data.revenue > 0, 0)
data["issues"] = data.order_id.map(issues.order_id.value_counts()).fillna(0).astype(int)
data["order_date"] = pd.to_datetime(data.order_date)
data["month"] = data.order_date.dt.strftime("%Y-%m")

COLS = ["order_id", "order_date", "month", "source_system", "city", "category", "order_status", "customer_id",
        "product_id", "revenue", "units", "payment_status", "delivery_status", "issues"]
wb = Workbook()
dash = wb.active
dash.title = "Dashboard"
ds, calc, rec = wb.create_sheet("Data"), wb.create_sheet("Calc"), wb.create_sheet("Reconciliation")
ds.append(COLS)
for row in data[COLS].itertuples(index=False):
    ds.append(list(row))
for cell in ds["B"][1:]:
    cell.number_format = "dd-mmm-yyyy"
rec.append(list(issues.columns))
for row in issues.itertuples(index=False):
    rec.append(list(row))

N = len(data) + 1


def rng(col):
    letter = "ABCDEFGHIJKLMN"[COLS.index(col)]
    return f"Data!${letter}$2:${letter}${N}"


BOLD = Font(name="Arial", bold=True)
HEAD = PatternFill("solid", fgColor="1F4E78")


def header(ws, row, col, labels):
    for i, label in enumerate(labels):
        c = ws.cell(row, col + i, label)
        c.font, c.fill = Font(name="Arial", bold=True, color="FFFFFF"), HEAD


dash["A1"] = "E-Commerce Data Integration Dashboard - ShopSphere"
dash["A1"].font = Font(name="Arial", bold=True, size=18, color="1F4E78")
dash["A2"] = "Edit yellow cells to filter."
filters = [("From date", data.order_date.min().to_pydatetime(), None), ("To date", data.order_date.max().to_pydatetime(), None),
           ("Source system", "All", "source_system"), ("City", "All", "city"),
           ("Category", "All", "category"), ("Order status", "All", "order_status")]
for i, (label, default, col) in enumerate(filters):
    r = 3 + i
    dash.cell(r, 1, label).font = BOLD
    c = dash.cell(r, 2, default)
    c.fill = PatternFill("solid", fgColor="FFF2CC")
    if col is None:
        c.number_format = "dd-mmm-yyyy"
    else:
        values = ["All"] + sorted(data[col].unique())
        letter = "PQRS"[i - 2]
        for j, v in enumerate(values):
            calc[f"{letter}{j+1}"] = v
        dv = DataValidation(type="list", formula1=f"Calc!${letter}$1:${letter}${len(values)}", allow_blank=False)
        dash.add_data_validation(dv)
        dv.add(c)

crit = f'{rng("order_date")},">="&Dashboard!$B$3,{rng("order_date")},"<="&Dashboard!$B$4'
for r, col in zip(range(5, 9), ["source_system", "city", "category", "order_status"]):
    crit += f',{rng(col)},IF(Dashboard!$B${r}="All","*",Dashboard!$B${r})'

kpis = [("Total orders", f"=COUNTIFS({crit})", "#,##0"),
        ("Total revenue (INR)", f'=SUMIFS({rng("revenue")},{crit})', "#,##0"),
        ("Units sold", f'=SUMIFS({rng("units")},{crit})', "#,##0"),
        ("Avg value per sale (INR)", f'=IFERROR(E4/COUNTIFS({crit},{rng("revenue")},">0"),0)', "#,##0"),
        ("Reconciliation issues", f'=SUMIFS({rng("issues")},{crit})', "#,##0"),
        ("Payments without order (unfiltered)", '=COUNTIF(Reconciliation!$A:$A,"PAYMENT_WITHOUT_ORDER")', "#,##0")]
header(dash, 2, 4, ["Key figure", "Value"])
for i, (label, formula, fmt) in enumerate(kpis):
    dash.cell(3 + i, 4, label).font = BOLD
    dash.cell(3 + i, 5, formula).number_format = fmt

row = 11
charts = 0


def chart(anchor_row, first, last, title, line=False, col=3):
    ch = LineChart() if line else BarChart()
    ch.title, ch.height, ch.width, ch.legend, ch.roundedCorners = title, 6, 15, None, False
    ch.title.overlay = False
    ch.add_data(Reference(dash, min_col=col, min_row=first, max_row=last))
    ch.set_categories(Reference(dash, min_col=1, min_row=first, max_row=last))
    ch.x_axis.delete = ch.y_axis.delete = False
    if line:
        ch.series[0].smooth = False
    global charts
    dash.add_chart(ch, "DH"[charts % 2] + str(11 + 13 * (charts // 2)))
    charts += 1


def table(title, column, keys, line=False):
    global row
    header(dash, row, 1, [title, "Orders", "Revenue (INR)"])
    first = row + 1
    for j, key in enumerate(keys):
        r = first + j
        dash.cell(r, 1, key)
        dash.cell(r, 2, f'=COUNTIFS({crit},{rng(column)},$A{r})')
        dash.cell(r, 3, f'=SUMIFS({rng("revenue")},{crit},{rng(column)},$A{r})').number_format = "#,##0"
    last = first + len(keys) - 1
    status = column in ("payment_status", "delivery_status")
    chart(row, first, last, title + (" (orders)" if status else " (revenue)"), line, 2 if status else 3)
    row = last + 2


table("Website vs Mobile", "source_system", ["Website", "Mobile App"])
table("Monthly trend", "month", sorted(data.month.unique()), line=True)
table("Category performance", "category", sorted(data.category.unique()))
table("Payment status", "payment_status", sorted(data.payment_status.unique()))
table("Delivery status", "delivery_status", sorted(data.delivery_status.unique()))


def top10(title, key, names, value, label, start_col):
    """Calc sheet holds a filtered score per key; dashboard ranks it with LARGE/MATCH."""
    global row
    keys = sorted(names)
    c_id, c_name, c_score = start_col, start_col + 1, start_col + 2
    L = lambda c: "ABCDEFGHIJKLMNO"[c - 1]
    for j, k in enumerate(keys, 1):
        calc.cell(j, c_id, k)
        calc.cell(j, c_name, names[k])
        calc.cell(j, c_score, f'=SUMIFS({rng(value)},{crit},{rng(key)},{L(c_id)}{j})+{j}/1000000')
    n = len(keys)
    header(dash, row, 1, [title, label])
    first = row + 1
    for t in range(1, min(10, n) + 1):
        r = row + t
        score = f"LARGE(Calc!${L(c_score)}$1:${L(c_score)}${n},{t})"
        pos = f"MATCH({score},Calc!${L(c_score)}$1:${L(c_score)}${n},0)"
        dash.cell(r, 1, f'=IF({score}<1,"-",INDEX(Calc!${L(c_name)}$1:${L(c_name)}${n},{pos}))')
        dash.cell(r, 2, f"=INT({score})").number_format = "#,##0"
    chart(row, first, row + min(10, n), title, col=2)
    row += min(10, n) + 2


top10("Top 10 products", "product_id", dict(zip(products.product_id, products.product_name)), "units", "Units", 1)
real = customers[customers.customer_id != "UNKNOWN"]
top10("Top 10 customers", "customer_id", dict(zip(real.customer_id, real.customer_name + " (" + real.customer_id + ")")),
      "revenue", "Purchase value (INR)", 5)

for ws in (dash, ds, calc, rec):
    for line in ws.iter_rows():
        for c in line:
            if c.font.name != "Arial":
                c.font = Font(name="Arial")
    for letter in "ABCDEFGHIJKLMN":
        ws.column_dimensions[letter].width = 17
dash.column_dimensions["A"].width = 30
dash.column_dimensions["D"].width = 36
for r in range(3, 9):
    dash.cell(r, 2).alignment = Alignment(horizontal="right")
for ws in (ds, rec):
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for c in ws[1]:
        c.font = BOLD
rec.column_dimensions["F"].width = 45
calc.sheet_state = "hidden"
dash["A9"] = "Revenue excludes cancelled and returned orders."
dash["A9"].font = Font(name="Arial", italic=True)
dash.page_setup.orientation = "landscape"
dash.page_setup.fitToHeight = 0
dash.sheet_properties.pageSetUpPr.fitToPage = True
(ROOT / "dashboard").mkdir(exist_ok=True)
wb.save(ROOT / "dashboard" / "ShopSphere_Dashboard.xlsx")
print("Dashboard created")
