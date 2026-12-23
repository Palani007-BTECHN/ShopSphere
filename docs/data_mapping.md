# Data Mapping Document
| Unified field | Website | Mobile | Rule |
|---|---|---|---|
| order_id | website_order_id | mobile_order_id | Prefix WEB- / MOB- |
| customer_id | customer_id | customer_mobile | Master id; mobile matched on 10 digits |
| product_id | product_id | item_code | item_code looked up in product_mapping.csv |
| order_date | order_date | purchase_date | Listed formats converted to YYYY-MM-DD |
| quantity | quantity | item_quantity | Positive whole number |
| unit_price | unit_price | selling_price | Currency text removed |
| order_status | order_status | status | DELIVERED=Delivered, IN_TRANSIT=Shipped, CONFIRMED=Placed, CANCELED=Cancelled, RTO=Returned |
| source_system | constant | constant | Website / Mobile App |

The source columns share no product attribute, so the item_code mapping is a maintained reference table
that the business must confirm.

## Customer matching
Profiles merge only when mobile matches and email or name also matches. A mobile shared by different
people is not auto-assigned; its mobile orders are marked `ambiguous_mobile` for manual review.
