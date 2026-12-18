# Data Quality Log

Findings from profiling the 9 Olist CSV files (see data_exploration_output.txt and data_checks_output.txt).

| ID | Table | Issue | Size | Status | Handling rule |
|---|---|---|---|---|---|
| DQ-01 | orders | order_approved_at is null | 160 rows (0.2%) | Confirmed | Keep as null; not used by any KPI |
| DQ-02 | orders | order_delivered_carrier_date is null | 1,783 rows (1.8%) | Confirmed | Keep as null |
| DQ-03 | orders | order_delivered_customer_date is null | 2,965 rows (3.0%); 2,957 are non-delivered statuses, 8 are 'delivered' | Confirmed | Exclude from delivery KPIs; the 8 delivered orders stay in revenue but are flagged |
| DQ-07 | order_reviews | Duplicate review_id (814); orders with 2+ reviews (547); orders with no review (768) | See counts | Confirmed | Left join; keep the latest review per order; review_id is not a unique key |
| DQ-11 | products, translation | 2 categories missing from the translation file: pc_gamer, portateis_cozinha_e_preparadores_de_alimentos | 2 categories | Confirmed | Add manual English mappings; fallback 'Unknown' |
| DQ-15 | order_payments | 2,961 orders have more than one payment row | 2,961 orders | Confirmed | Aggregate to one row per order before joining to items |
| DQ-16 | order_payments | payment_installments = 0 | 2 rows | Confirmed | Treat as 1 instalment, flag it |
| DQ-17 | order_payments | payment_type 'not_defined' | 3 rows | Confirmed | Map to 'Unknown' |
| DQ-18 | order_items | Orders with several items cause join fan-out | 9,803 orders | Confirmed | Fact grain is one row per order item; never join payments at item grain |
| DQ-19 | orders, order_items | Orders with no items | 775 orders | Confirmed | Exclude from the sales fact; keep in order counts for cancellation analysis |
| DQ-20 | order_items, products, sellers | Orphan product or seller keys | 0 rows | Confirmed (clean) | Add as an automated check in the pipeline |