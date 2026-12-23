-- Member 3: record counts and relationship checks
USE ShopSphere_Ecommerce_DB;
SELECT 'Customers' AS table_name, COUNT(*) AS total_rows FROM Customers
UNION ALL SELECT 'Products', COUNT(*) FROM Products
UNION ALL SELECT 'Orders', COUNT(*) FROM Orders
UNION ALL SELECT 'Order_Items', COUNT(*) FROM Order_Items
UNION ALL SELECT 'Payments', COUNT(*) FROM Payments
UNION ALL SELECT 'Deliveries', COUNT(*) FROM Deliveries;
-- Expected result for both checks: 0
SELECT COUNT(*) AS orders_without_items FROM Orders o LEFT JOIN Order_Items i USING (order_id) WHERE i.order_id IS NULL;
SELECT COUNT(*) AS amount_header_vs_items FROM Orders o JOIN Order_Items i USING (order_id) WHERE o.order_amount <> i.line_amount;
