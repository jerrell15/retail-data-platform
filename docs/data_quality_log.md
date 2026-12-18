# Data Quality Log

Findings from profiling the 9 Olist CSV files (see data_exploration_output.txt and data_checks_output.txt).

| ID | Table | Issue | Size | Status | Handling rule |
|---|---|---|---|---|---|
| DQ-01 | orders | order_approved_at is null | 160 rows (0.2%) | Confirmed | Keep as null; not used by any KPI |
| DQ-02 | orders | order_delivered_carrier_date is null | 1,783 rows (1.8%) | Confirmed | Keep as null |
| DQ-03 | orders | order_delivered_customer_date is null | 2,965 rows (3.0%) | Confirmed | Exclude from delivery KPIs; check whether any delivered orders are affected |
| DQ-04 | orders, order_items, reviews | Dates and timestamps are read as text | All date columns | Confirmed | Cast to timestamp in the silver layer |
| DQ-05 | order_reviews | review_comment_title mostly empty | 87,656 rows (88.3%) | Confirmed | Drop title from gold; keep a has_comment flag |
| DQ-06 | order_reviews | review_comment_message often empty | 58,247 rows (58.7%) | Confirmed | Keep as null; not used in KPIs |
| DQ-07 | order_reviews | 99,224 reviews vs 99,441 orders; some orders may have several reviews or none | To verify | To verify | Keep the latest review per order |
| DQ-08 | products | Category, name length, description length and photo count missing together | 610 rows (1.9%) | Confirmed | Replace missing category with 'Unknown' |
| DQ-09 | products | Weight and dimensions missing | 2 rows | Confirmed | Keep as null; not used in KPIs |
| DQ-10 | products | Column names misspelled (product_name_lenght, product_description_lenght) | 2 columns | Confirmed | Rename in silver |
| DQ-11 | products, translation | Category names are in Portuguese; translation file has 71 rows | To verify coverage | To verify | Join to English names; fallback 'Unknown' |
| DQ-12 | geolocation | Fully duplicated rows; several coordinates per zip prefix | 261,831 rows (26.2%) | Confirmed | Deduplicate to one row per zip prefix if used |
| DQ-13 | customers, sellers, geolocation | Zip prefixes stored as integers, so leading zeros are lost | All rows | Confirmed | Store as a zero-padded 5-character string |
| DQ-14 | customers | customer_id is one per order (99,441 rows = number of orders) | All rows | Confirmed | Use customer_unique_id to identify a person |
| DQ-15 | order_payments | 103,886 payment rows vs 99,441 orders | To verify | To verify | Aggregate to one row per order before joining to items |