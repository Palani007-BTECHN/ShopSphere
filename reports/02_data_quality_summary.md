# Data Quality Summary

| Check | Count |
|---|---|
| products: duplicate rows removed | 0 |
| orders: duplicate rows removed | 3 |
| orders: rejected, invalid product reference | 1 |
| orders: rejected, invalid date | 0 |
| orders: rejected, invalid quantity | 1 |
| orders: price filled from product master | 0 |
| orders: customer missing (kept as UNKNOWN) | 1 |
| orders: shared mobile, needs manual review | 2 |
| orders: possible cross-channel duplicates to review | 0 |
| customers: duplicate profiles merged | 1 |
| customers: invalid or missing mobile | 0 |
| payments: duplicate rows removed | 1 |
| payments: reference has no matching order | 1 |
| payments: rejected, invalid amount | 1 |
| deliveries: duplicate rows removed | 0 |
| deliveries: reference has no matching order | 0 |
| orders: paid amount differs from order amount | 12 |
| orders: without any payment record | 12 |
| orders: without delivery record (not cancelled) | 35 |
