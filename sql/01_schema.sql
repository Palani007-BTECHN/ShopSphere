-- Member 3: central database
CREATE DATABASE IF NOT EXISTS ShopSphere_Ecommerce_DB;
USE ShopSphere_Ecommerce_DB;

CREATE TABLE IF NOT EXISTS Customers (
  customer_id VARCHAR(20) PRIMARY KEY, customer_name VARCHAR(100) NOT NULL, email VARCHAR(150),
  mobile_number VARCHAR(15), city VARCHAR(60), registration_date DATE, row_hash CHAR(32) NOT NULL,
  INDEX idx_cust_mobile (mobile_number), INDEX idx_cust_city (city));

CREATE TABLE IF NOT EXISTS Products (
  product_id VARCHAR(20) PRIMARY KEY, product_name VARCHAR(150) NOT NULL, category VARCHAR(60),
  brand VARCHAR(60), unit_price DECIMAL(12,2), stock_quantity INT, row_hash CHAR(32) NOT NULL,
  INDEX idx_prod_category (category));

CREATE TABLE IF NOT EXISTS Product_Mapping (
  item_code VARCHAR(20) PRIMARY KEY, product_id VARCHAR(20) NOT NULL, row_hash CHAR(32) NOT NULL,
  FOREIGN KEY (product_id) REFERENCES Products(product_id));

CREATE TABLE IF NOT EXISTS Orders (
  order_id VARCHAR(30) PRIMARY KEY, source_order_id VARCHAR(20) NOT NULL,
  source_system VARCHAR(20) NOT NULL, customer_id VARCHAR(20) NOT NULL, order_date DATE NOT NULL,
  order_status VARCHAR(20) NOT NULL, order_amount DECIMAL(12,2) NOT NULL, match_note VARCHAR(40),
  row_hash CHAR(32) NOT NULL,
  UNIQUE KEY uq_source_order (source_system, source_order_id),
  INDEX idx_order_date (order_date), INDEX idx_order_status (order_status),
  FOREIGN KEY (customer_id) REFERENCES Customers(customer_id));

CREATE TABLE IF NOT EXISTS Order_Items (
  order_id VARCHAR(30) NOT NULL, product_id VARCHAR(20) NOT NULL, quantity INT NOT NULL,
  unit_price DECIMAL(12,2) NOT NULL, line_amount DECIMAL(12,2) NOT NULL, row_hash CHAR(32) NOT NULL,
  PRIMARY KEY (order_id), INDEX idx_item_product (product_id),
  FOREIGN KEY (order_id) REFERENCES Orders(order_id),
  FOREIGN KEY (product_id) REFERENCES Products(product_id));

-- order_id is NULL for orphan records so that reconciliation can still report them
CREATE TABLE IF NOT EXISTS Payments (
  payment_id VARCHAR(20) PRIMARY KEY, order_reference VARCHAR(20), order_id VARCHAR(30),
  payment_date DATE, payment_method VARCHAR(30), payment_amount DECIMAL(12,2), payment_status VARCHAR(20),
  row_hash CHAR(32) NOT NULL, INDEX idx_pay_status (payment_status),
  FOREIGN KEY (order_id) REFERENCES Orders(order_id));

CREATE TABLE IF NOT EXISTS Deliveries (
  delivery_id VARCHAR(20) PRIMARY KEY, order_reference VARCHAR(20), order_id VARCHAR(30),
  courier_partner VARCHAR(40), dispatch_date DATE, delivery_date DATE, delivery_status VARCHAR(20),
  row_hash CHAR(32) NOT NULL, INDEX idx_del_status (delivery_status),
  FOREIGN KEY (order_id) REFERENCES Orders(order_id));

CREATE TABLE IF NOT EXISTS ETL_Load_Log (
  log_id INT AUTO_INCREMENT PRIMARY KEY, loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  table_name VARCHAR(40), new_rows INT, changed_rows INT, unchanged_rows INT);
