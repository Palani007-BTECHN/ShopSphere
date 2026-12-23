-- Member 4, Stage 06 (SQL version of src/m4_reconcile.py)
USE ShopSphere_Ecommerce_DB;
-- 36 Orders without payment
SELECT o.* FROM Orders o LEFT JOIN Payments p USING (order_id) WHERE p.payment_id IS NULL;
-- 37 Payments without order
SELECT * FROM Payments WHERE order_id IS NULL;
-- 38 Amount mismatch
SELECT o.order_id, o.order_amount, SUM(p.payment_amount) AS paid
FROM Orders o JOIN Payments p ON p.order_id=o.order_id AND p.payment_status='Success'
WHERE o.order_status<>'Cancelled' GROUP BY o.order_id, o.order_amount HAVING ABS(paid-o.order_amount)>0.01;
-- 39 Cancelled but successfully paid
SELECT DISTINCT o.order_id, o.order_amount FROM Orders o JOIN Payments p USING (order_id)
WHERE o.order_status='Cancelled' AND p.payment_status='Success';
-- 40 Paid but no delivery record
SELECT DISTINCT o.order_id, o.order_status FROM Orders o JOIN Payments p ON p.order_id=o.order_id AND p.payment_status='Success'
LEFT JOIN Deliveries d ON d.order_id=o.order_id WHERE d.delivery_id IS NULL AND o.order_status<>'Cancelled';
-- 41 Delivered although cancelled
SELECT o.order_id, d.delivery_id, d.delivery_date FROM Orders o JOIN Deliveries d USING (order_id)
WHERE o.order_status='Cancelled' AND d.delivery_status='Delivered';
