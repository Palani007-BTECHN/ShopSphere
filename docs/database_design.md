# Database Design (ShopSphere_Ecommerce_DB)
    Customers 1--* Orders 1--* Order_Items *--1 Products 1--* Product_Mapping
    Orders 1--* Payments
    Orders 1--* Deliveries
- `UNIQUE(source_system, source_order_id)` blocks duplicate order insertion.
- Orphan payments/deliveries keep `order_reference` with a NULL `order_id`.
- `row_hash` detects changed rows; `ETL_Load_Log` records each load.
- Indexes: order date and status, mobile, city, category, payment and delivery status.
- Each source order has one product, so Order_Items holds one row per order.
