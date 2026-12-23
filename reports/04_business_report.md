# Business Intelligence Report

## 25 Website vs mobile orders
2 rows

| source_system | total_orders |
|---|---|
| Mobile App | 120 |
| Website | 181 |

## 26a Sales by category
6 rows

| category | units | revenue |
|---|---|---|
| Electronics | 170 | 427500.00 |
| Footwear | 47 | 99500.00 |
| Home | 59 | 93900.00 |
| Fashion | 55 | 60200.00 |
| Accessories | 27 | 43000.00 |
| Beauty | 62 | 20660.00 |

## 26b Top 10 selling products
10 rows

| product_id | product_name | units | revenue |
|---|---|---|---|
| PROD101 | Wireless Headphones | 64 | 160000.00 |
| PROD102 | Smart Watch | 42 | 134400.00 |
| PROD107 | Cotton T-Shirt | 38 | 22800.00 |
| PROD103 | Power Bank | 35 | 49000.00 |
| PROD112 | Face Wash | 35 | 7700.00 |
| PROD104 | Bluetooth Speaker | 29 | 84100.00 |
| PROD111 | Bedsheet Set | 28 | 36400.00 |
| PROD113 | Sunscreen | 27 | 12960.00 |
| PROD106 | Sandals | 25 | 22500.00 |
| PROD105 | Running Shoes | 22 | 77000.00 |

## 27 Top 10 customers
10 rows

| customer_id | customer_name | orders_count | purchase_value |
|---|---|---|---|
| C003 | Vihaan Rao | 11 | 37750.00 |
| C024 | Ananya Verma | 11 | 36240.00 |
| C030 | Kavya Shetty | 10 | 33980.00 |
| C032 | Priya Joshi | 10 | 28620.00 |
| C025 | Arjun Singh | 8 | 28560.00 |
| C007 | Ishaan Gupta | 8 | 27720.00 |
| C029 | Rohan Thomas | 9 | 27660.00 |
| C002 | Diya Reddy | 7 | 27100.00 |
| C033 | Karthik Devi | 4 | 26400.00 |
| C015 | Rahul Jain | 6 | 22640.00 |

## 28a Daily revenue
133 rows (first 40 shown)

| order_date | revenue |
|---|---|
| 2026-07-01 | 1400.00 |
| 2026-07-04 | 2500.00 |
| 2026-07-05 | 1200.00 |
| 2026-07-07 | 2400.00 |
| 2026-07-08 | 9560.00 |
| 2026-07-10 | 900.00 |
| 2026-07-12 | 5840.00 |
| 2026-07-13 | 6800.00 |
| 2026-07-14 | 6200.00 |
| 2026-07-15 | 220.00 |
| 2026-07-16 | 3200.00 |
| 2026-07-18 | 2600.00 |
| 2026-07-19 | 13900.00 |
| 2026-07-20 | 4640.00 |
| 2026-07-22 | 5080.00 |
| 2026-07-24 | 6100.00 |
| 2026-07-25 | 3200.00 |
| 2026-07-27 | 8700.00 |
| 2026-07-28 | 10200.00 |
| 2026-07-29 | 5700.00 |
| 2026-07-30 | 9400.00 |
| 2026-07-31 | 5640.00 |
| 2026-08-03 | 1480.00 |
| 2026-08-04 | 9600.00 |
| 2026-08-05 | 2500.00 |
| 2026-08-06 | 4020.00 |
| 2026-08-07 | 9200.00 |
| 2026-08-08 | 600.00 |
| 2026-08-10 | 3700.00 |
| 2026-08-11 | 11200.00 |
| 2026-08-12 | 220.00 |
| 2026-08-13 | 5000.00 |
| 2026-08-14 | 4740.00 |
| 2026-08-15 | 1800.00 |
| 2026-08-17 | 3280.00 |
| 2026-08-18 | 2700.00 |
| 2026-08-19 | 450.00 |
| 2026-08-20 | 450.00 |
| 2026-08-21 | 4700.00 |
| 2026-08-22 | 1800.00 |

## 28b Monthly revenue
6 rows

| month_label | revenue |
|---|---|
| 2026-07 | 115380.00 |
| 2026-08 | 112880.00 |
| 2026-09 | 139100.00 |
| 2026-10 | 175340.00 |
| 2026-11 | 126400.00 |
| 2026-12 | 75660.00 |

## 29a Payment method summary
5 rows

| payment_method | attempts | successful | collected |
|---|---|---|---|
| Credit Card | 61 | 49 | 166900.00 |
| UPI | 62 | 51 | 159739.00 |
| Debit Card | 58 | 50 | 156650.00 |
| Net Banking | 62 | 52 | 138720.00 |
| COD | 62 | 49 | 114350.00 |

## 29b Failed payments
31 rows

| payment_id | order_reference | payment_date | payment_method | payment_amount |
|---|---|---|---|---|
| PAY0120 | W1116 | 2026-07-08 | Credit Card | 1400.00 |
| PAY0028 | W1026 | 2026-07-19 | Credit Card | 3200.00 |
| PAY0227 | M5042 | 2026-07-27 | Net Banking | 7500.00 |
| PAY0250 | M5065 | 2026-08-04 | Debit Card | 480.00 |
| PAY0008 | W1008 | 2026-08-05 | Credit Card | 900.00 |
| PAY0121 | W1117 | 2026-08-06 | COD | 3800.00 |
| PAY0035 | W1032 | 2026-08-09 | Debit Card | 220.00 |
| PAY0291 | M5109 | 2026-08-12 | Debit Card | 220.00 |
| PAY0023 | W1022 | 2026-08-25 | Net Banking | 1800.00 |
| PAY0015 | W1015 | 2026-08-27 | UPI | 8700.00 |
| PAY0099 | W1098 | 2026-08-27 | COD | 5400.00 |
| PAY0064 | W1065 | 2026-08-28 | UPI | 3200.00 |
| PAY0297 | M5114 | 2026-08-30 | UPI | 7500.00 |
| PAY0034 | W1031 | 2026-09-02 | COD | 8700.00 |
| PAY0006 | W1006 | 2026-09-07 | Net Banking | 9600.00 |
| PAY0194 | M5009 | 2026-09-08 | Debit Card | 1300.00 |
| PAY0275 | M5091 | 2026-09-20 | Credit Card | 1400.00 |
| PAY0285 | M5103 | 2026-09-29 | UPI | 1800.00 |
| PAY0021 | W1020 | 2026-10-13 | UPI | 1800.00 |
| PAY0097 | W1096 | 2026-10-15 | COD | 9600.00 |
| PAY0074 | W1074 | 2026-10-21 | Credit Card | 4400.00 |
| PAY0187 | M5002 | 2026-11-03 | COD | 2700.00 |
| PAY0088 | W1087 | 2026-11-14 | UPI | 3600.00 |
| PAY0295 | M5112 | 2026-11-18 | Credit Card | 8700.00 |
| PAY0137 | W1132 | 2026-11-20 | COD | 4200.00 |
| PAY0101 | W1099 | 2026-11-27 | COD | 220.00 |
| PAY0153 | W1149 | 2026-12-09 | Credit Card | 1300.00 |
| PAY0103 | W1100 | 2026-12-10 | UPI | 480.00 |
| PAY0171 | W1167 | 2026-12-12 | Net Banking | 1800.00 |
| PAY0280 | M5096 | 2026-12-13 | Net Banking | 1300.00 |
| PAY0026 | W1024 | 2026-12-16 | Debit Card | 600.00 |

## 30a Cancelled orders
30 rows

| order_id | order_date | customer_id | order_amount |
|---|---|---|---|
| MOB-M5002 | 2026-11-03 | C021 | 2700.00 |
| MOB-M5007 | 2026-08-14 | C027 | 480.00 |
| MOB-M5031 | 2026-11-12 | C003 | 220.00 |
| MOB-M5053 | 2026-07-06 | C022 | 2200.00 |
| MOB-M5057 | 2026-12-06 | C012 | 220.00 |
| MOB-M5065 | 2026-08-04 | C027 | 480.00 |
| MOB-M5078 | 2026-09-06 | C014 | 2500.00 |
| MOB-M5091 | 2026-09-20 | C029 | 1400.00 |
| MOB-M5096 | 2026-12-13 | C029 | 1300.00 |
| MOB-M5103 | 2026-09-29 | C037 | 1800.00 |
| MOB-M5112 | 2026-11-18 | C006 | 8700.00 |
| WEB-W1003 | 2026-10-06 | C004 | 5000.00 |
| WEB-W1004 | 2026-08-23 | C005 | 5000.00 |
| WEB-W1006 | 2026-09-07 | C005 | 9600.00 |
| WEB-W1008 | 2026-08-05 | C033 | 900.00 |
| WEB-W1019 | 2026-07-13 | C035 | 220.00 |
| WEB-W1020 | 2026-10-13 | C032 | 1800.00 |
| WEB-W1024 | 2026-12-16 | C038 | 600.00 |
| WEB-W1031 | 2026-09-02 | C007 | 8700.00 |
| WEB-W1032 | 2026-08-09 | C016 | 220.00 |
| WEB-W1048 | 2026-07-16 | C014 | 440.00 |
| WEB-W1073 | 2026-08-01 | C030 | 900.00 |
| WEB-W1081 | 2026-10-25 | C036 | 3200.00 |
| WEB-W1087 | 2026-11-14 | C025 | 3600.00 |
| WEB-W1091 | 2026-09-04 | C001 | 960.00 |
| WEB-W1096 | 2026-10-15 | C012 | 9600.00 |
| WEB-W1116 | 2026-07-08 | C012 | 1400.00 |
| WEB-W1122 | 2026-10-20 | C002 | 900.00 |
| WEB-W1132 | 2026-11-20 | C025 | 4200.00 |
| WEB-W1143 | 2026-09-04 | C014 | 660.00 |

## 30b Orders pending delivery
69 rows (first 40 shown)

| order_id | order_date | order_status | delivery_status |
|---|---|---|---|
| MOB-M5003 | 2026-11-17 | Placed | No delivery record |
| MOB-M5010 | 2026-08-14 | Placed | No delivery record |
| MOB-M5012 | 2026-07-31 | Shipped | In Transit |
| MOB-M5015 | 2026-09-22 | Shipped | In Transit |
| MOB-M5016 | 2026-11-22 | Shipped | In Transit |
| MOB-M5019 | 2026-09-15 | Delivered | No delivery record |
| MOB-M5021 | 2026-10-11 | Placed | No delivery record |
| MOB-M5025 | 2026-10-08 | Shipped | In Transit |
| MOB-M5026 | 2026-07-19 | Shipped | In Transit |
| MOB-M5027 | 2026-07-31 | Shipped | In Transit |
| MOB-M5037 | 2026-07-20 | Shipped | In Transit |
| MOB-M5040 | 2026-11-19 | Shipped | In Transit |
| MOB-M5044 | 2026-07-20 | Shipped | In Transit |
| MOB-M5046 | 2026-11-25 | Placed | No delivery record |
| MOB-M5048 | 2026-08-31 | Placed | No delivery record |
| MOB-M5049 | 2026-11-17 | Shipped | In Transit |
| MOB-M5051 | 2026-10-23 | Shipped | In Transit |
| MOB-M5066 | 2026-09-02 | Shipped | In Transit |
| MOB-M5074 | 2026-08-25 | Placed | No delivery record |
| MOB-M5079 | 2026-10-15 | Shipped | In Transit |
| MOB-M5081 | 2026-09-18 | Shipped | In Transit |
| MOB-M5083 | 2026-07-15 | Delivered | No delivery record |
| MOB-M5090 | 2026-07-20 | Shipped | In Transit |
| MOB-M5094 | 2026-07-08 | Shipped | In Transit |
| MOB-M5095 | 2026-08-03 | Shipped | In Transit |
| MOB-M5097 | 2026-07-13 | Placed | No delivery record |
| MOB-M5100 | 2026-10-06 | Delivered | No delivery record |
| MOB-M5105 | 2026-07-16 | Placed | No delivery record |
| MOB-M5106 | 2026-09-25 | Shipped | In Transit |
| MOB-M5107 | 2026-11-28 | Delivered | No delivery record |
| MOB-M5109 | 2026-08-12 | Delivered | No delivery record |
| WEB-W1002 | 2026-12-17 | Placed | No delivery record |
| WEB-W1011 | 2026-11-07 | Placed | No delivery record |
| WEB-W1013 | 2026-07-22 | Placed | No delivery record |
| WEB-W1014 | 2026-10-17 | Shipped | In Transit |
| WEB-W1029 | 2026-09-09 | Shipped | In Transit |
| WEB-W1037 | 2026-10-07 | Shipped | In Transit |
| WEB-W1038 | 2026-10-02 | Shipped | In Transit |
| WEB-W1041 | 2026-11-08 | Shipped | In Transit |
| WEB-W1043 | 2026-10-07 | Shipped | In Transit |

## 31 Delivered vs returned
2 rows

| order_status | orders_count |
|---|---|
| Delivered | 192 |
| Returned | 19 |

## 32 City-wise summary
6 rows

| city | customers | orders_count | revenue |
|---|---|---|---|
| Chennai | 8 | 58 | 178230.00 |
| Pune | 8 | 42 | 151540.00 |
| Hyderabad | 8 | 55 | 147980.00 |
| Bengaluru | 6 | 32 | 85800.00 |
| Mumbai | 6 | 33 | 83390.00 |
| Delhi | 5 | 29 | 82920.00 |

## 33 Low stock (10 or fewer) but high sales (at least the average units per product)
5 rows

| product_id | product_name | stock_quantity | units_sold |
|---|---|---|---|
| PROD101 | Wireless Headphones | 6 | 64 |
| PROD102 | Smart Watch | 4 | 42 |
| PROD107 | Cotton T-Shirt | 4 | 38 |
| PROD112 | Face Wash | 4 | 35 |
| PROD104 | Bluetooth Speaker | 8 | 29 |

## 34 Repeat customers
40 rows

| customer_id | customer_name | orders_count |
|---|---|---|
| C003 | Vihaan Rao | 11 |
| C024 | Ananya Verma | 11 |
| C030 | Kavya Shetty | 10 |
| C032 | Priya Joshi | 10 |
| C028 | Meera Jain | 9 |
| C016 | Nisha Thomas | 9 |
| C029 | Rohan Thomas | 9 |
| C025 | Arjun Singh | 8 |
| C004 | Ananya Iyer | 8 |
| C007 | Ishaan Gupta | 8 |
| C039 | Nikhil Khan | 7 |
| C011 | Aditya Verma | 7 |
| C012 | Priya Singh | 7 |
| C002 | Diya Reddy | 7 |
| C006 | Sara Khan | 7 |
| C019 | Nikhil Joshi | 6 |
| C020 | Lakshmi Devi | 6 |
| C009 | Rohan Das | 6 |
| C021 | Aarav Pillai | 6 |
| C015 | Rahul Jain | 6 |
| C013 | Karthik Kumar | 6 |
| C008 | Meera Pillai | 5 |
| C027 | Ishaan Patil | 5 |
| C026 | Sara Kumar | 5 |
| C001 | Aarav Sharma | 5 |
| C035 | Rahul Reddy | 5 |
| C034 | Sneha Sharma | 5 |
| C010 | Kavya Menon | 5 |
| C018 | Pooja Bose | 5 |
| C031 | Aditya Bose | 5 |
| C022 | Diya Das | 5 |
| C037 | Varun Iyer | 5 |
| C040 | Lakshmi Gupta | 4 |
| C005 | Arjun Nair | 4 |
| C038 | Pooja Nair | 4 |
| C033 | Karthik Devi | 4 |
| C017 | Varun Shetty | 4 |
| C023 | Vihaan Menon | 4 |
| C014 | Sneha Patil | 3 |
| C036 | Nisha Rao | 3 |

## 35 Payment differs from order amount
12 rows

| order_id | order_amount | paid | difference |
|---|---|---|---|
| MOB-M5011 | 1400.00 | 1300.00 | -100.00 |
| MOB-M5044 | 1400.00 | 1300.00 | -100.00 |
| MOB-M5120 | 7500.00 | 7400.00 | -100.00 |
| WEB-W1001 | 5000.00 | 4500.00 | -500.00 |
| WEB-W1025 | 3500.00 | 3400.00 | -100.00 |
| WEB-W1057 | 5800.00 | 5700.00 | -100.00 |
| WEB-W1079 | 7500.00 | 7400.00 | -100.00 |
| WEB-W1082 | 2600.00 | 2500.00 | -100.00 |
| WEB-W1093 | 9600.00 | 9500.00 | -100.00 |
| WEB-W1134 | 660.00 | 560.00 | -100.00 |
| WEB-W1141 | 3500.00 | 3400.00 | -100.00 |
| WEB-W1145 | 7500.00 | 7400.00 | -100.00 |
