# Power BI dashboard (build in Power BI Desktop, about 30 minutes)
1. Get data > Text/CSV: in data/cleaned load orders, order_items, products, customers, payments, deliveries
   (or Get data > MySQL database: ShopSphere_Ecommerce_DB).
2. Model view, one-to-many: customers→orders, orders→order_items, products→order_items, orders→payments, orders→deliveries.
   Load reports/reconciliation_issues.csv and relate orders→reconciliation_issues on order_id.
3. Measures:
   Total Orders = DISTINCTCOUNT(orders[order_id])
   Revenue = CALCULATE(SUM(order_items[line_amount]), NOT(orders[order_status] IN {"Cancelled","Returned"}))
   Issues = COUNTROWS(reconciliation_issues)
4. Visuals: cards (the three measures); column by source_system; line by order_date month; bar by category;
   top 10 product_name and customer_name (Top N filter); donuts for payment_status and delivery_status.
5. Slicers: order_date, source_system, city, category, order_status. For the category slicer to filter orders,
   set the orders–order_items relationship to filter in both directions.
6. Save as dashboard/ShopSphere.pbix.
