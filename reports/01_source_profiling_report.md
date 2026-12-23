# Source Data Profiling Report

## website_orders
- Records: 185
- Columns: 7
- Exact duplicate rows: 2
- Duplicate `website_order_id` values: 2

| Column | Type | Missing | Distinct |
|---|---|---|---|
| website_order_id | text | 0 | 183 |
| customer_id | text | 1 | 41 |
| product_id | text | 0 | 16 |
| order_date | date (text) | 0 | 120 |
| quantity | numeric | 0 | 4 |
| unit_price | numeric | 0 | 16 |
| order_status | text | 0 | 5 |

## mobile_orders
- Records: 121
- Columns: 7
- Exact duplicate rows: 1
- Duplicate `mobile_order_id` values: 1

| Column | Type | Missing | Distinct |
|---|---|---|---|
| mobile_order_id | text | 0 | 120 |
| customer_mobile | text | 0 | 79 |
| item_code | text | 0 | 15 |
| purchase_date | date (text) | 0 | 102 |
| item_quantity | numeric | 0 | 3 |
| selling_price | text | 0 | 24 |
| status | text | 0 | 5 |

## customers
- Records: 42
- Columns: 6
- Exact duplicate rows: 0
- Duplicate `customer_id` values: 0

| Column | Type | Missing | Distinct |
|---|---|---|---|
| customer_id | text | 0 | 42 |
| customer_name | text | 0 | 41 |
| email | text | 0 | 41 |
| mobile_number | text | 0 | 41 |
| city | text | 0 | 6 |
| registration_date | date (text) | 0 | 41 |

## products
- Records: 15
- Columns: 6
- Exact duplicate rows: 0
- Duplicate `product_id` values: 0

| Column | Type | Missing | Distinct |
|---|---|---|---|
| product_id | text | 0 | 15 |
| product_name | text | 0 | 15 |
| category | text | 0 | 6 |
| brand | text | 0 | 15 |
| unit_price | numeric | 0 | 15 |
| stock_quantity | numeric | 0 | 6 |

## payments
- Records: 307
- Columns: 6
- Exact duplicate rows: 1
- Duplicate `payment_id` values: 1

| Column | Type | Missing | Distinct |
|---|---|---|---|
| payment_id | text | 0 | 306 |
| order_reference | text | 0 | 290 |
| payment_date | date (text) | 0 | 142 |
| payment_method | text | 0 | 5 |
| payment_amount | text | 0 | 49 |
| payment_status | text | 0 | 4 |

## deliveries
- Records: 237
- Columns: 6
- Exact duplicate rows: 0
- Duplicate `delivery_id` values: 0

| Column | Type | Missing | Distinct |
|---|---|---|---|
| delivery_id | text | 0 | 237 |
| order_reference | text | 0 | 237 |
| courier_partner | text | 0 | 4 |
| dispatch_date | date (text) | 0 | 125 |
| delivery_date | date (text) | 34 | 119 |
| delivery_status | text | 0 | 3 |

## Website vs mobile structure
| Meaning | Website | Mobile |
|---|---|---|
| Order id | website_order_id | mobile_order_id |
| Customer | customer_id | customer_mobile |
| Product | product_id | item_code |
| Date | order_date | purchase_date |
| Quantity | quantity | item_quantity |
| Price | unit_price | selling_price |
| Status | order_status | status |

## Common business keys
- customer_id and mobile_number (customer)
- product_id, via item_code mapping (product)
- order_reference to website/mobile order id (payments, deliveries)
