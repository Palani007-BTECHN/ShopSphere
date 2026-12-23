-- Member 4, Stage 05. Revenue = value of orders that are not Cancelled or Returned.
USE ShopSphere_Ecommerce_DB;
CREATE OR REPLACE VIEW v_sales AS
SELECT o.order_id, o.source_system, o.order_date, o.order_status, o.customer_id, c.customer_name, c.city,
       p.product_id, p.product_name, p.category, p.stock_quantity, i.quantity, i.line_amount
FROM Orders o JOIN Order_Items i USING (order_id)
JOIN Products p ON p.product_id = i.product_id
JOIN Customers c ON c.customer_id = o.customer_id;
CREATE OR REPLACE VIEW v_valid_sales AS
SELECT * FROM v_sales WHERE order_status NOT IN ('Cancelled','Returned');

-- 25 Website vs mobile orders
SELECT source_system, COUNT(*) AS total_orders FROM Orders GROUP BY source_system;
-- 26a Sales by category
SELECT category, SUM(quantity) AS units, SUM(line_amount) AS revenue FROM v_valid_sales GROUP BY category ORDER BY revenue DESC;
-- 26b Top 10 selling products
SELECT product_id, product_name, SUM(quantity) AS units, SUM(line_amount) AS revenue
FROM v_valid_sales GROUP BY product_id, product_name ORDER BY units DESC, revenue DESC LIMIT 10;
-- 27 Top 10 customers
SELECT customer_id, customer_name, COUNT(*) AS orders_count, SUM(line_amount) AS purchase_value
FROM v_valid_sales WHERE customer_id <> 'UNKNOWN' GROUP BY customer_id, customer_name ORDER BY purchase_value DESC LIMIT 10;
-- 28a Daily revenue
SELECT order_date, SUM(line_amount) AS revenue FROM v_valid_sales GROUP BY order_date ORDER BY order_date;
-- 28b Monthly revenue
SELECT DATE_FORMAT(order_date,'%Y-%m') AS month_label, SUM(line_amount) AS revenue FROM v_valid_sales GROUP BY month_label ORDER BY month_label;
-- 29a Payment method summary
SELECT payment_method, COUNT(*) AS attempts, SUM(payment_status='Success') AS successful,
       SUM(IF(payment_status='Success', payment_amount, 0)) AS collected FROM Payments GROUP BY payment_method ORDER BY collected DESC;
-- 29b Failed payments
SELECT payment_id, order_reference, payment_date, payment_method, payment_amount FROM Payments WHERE payment_status='Failed' ORDER BY payment_date;
-- 30a Cancelled orders
SELECT order_id, order_date, customer_id, order_amount FROM Orders WHERE order_status='Cancelled';
-- 30b Orders pending delivery
SELECT o.order_id, o.order_date, o.order_status, COALESCE(d.delivery_status,'No delivery record') AS delivery_status
FROM Orders o LEFT JOIN Deliveries d USING (order_id)
WHERE o.order_status NOT IN ('Cancelled','Returned') AND (d.delivery_status IS NULL OR d.delivery_status <> 'Delivered');
-- 31 Delivered vs returned
SELECT order_status, COUNT(*) AS orders_count FROM Orders WHERE order_status IN ('Delivered','Returned') GROUP BY order_status;
-- 32 City-wise summary
SELECT c.city, COUNT(DISTINCT c.customer_id) AS customers, COUNT(v.order_id) AS orders_count, COALESCE(SUM(v.line_amount),0) AS revenue
FROM Customers c LEFT JOIN v_valid_sales v ON v.customer_id = c.customer_id
WHERE c.customer_id <> 'UNKNOWN' GROUP BY c.city ORDER BY revenue DESC;
-- 33 Low stock (10 or fewer) but high sales (at least the average units per product)
SELECT product_id, product_name, stock_quantity, SUM(quantity) AS units_sold FROM v_valid_sales
GROUP BY product_id, product_name, stock_quantity
HAVING stock_quantity <= 10 AND units_sold >= (SELECT SUM(quantity)/COUNT(DISTINCT product_id) FROM v_valid_sales)
ORDER BY units_sold DESC;
-- 34 Repeat customers
SELECT customer_id, customer_name, COUNT(*) AS orders_count FROM v_valid_sales WHERE customer_id <> 'UNKNOWN'
GROUP BY customer_id, customer_name HAVING COUNT(*) > 1 ORDER BY orders_count DESC;
-- 35 Payment differs from order amount
SELECT o.order_id, o.order_amount, SUM(p.payment_amount) AS paid, SUM(p.payment_amount) - o.order_amount AS difference
FROM Orders o JOIN Payments p ON p.order_id = o.order_id AND p.payment_status='Success'
WHERE o.order_status <> 'Cancelled' GROUP BY o.order_id, o.order_amount HAVING ABS(difference) > 0.01;
