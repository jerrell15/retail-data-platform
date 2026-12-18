import pandas as pd

orders = pd.read_csv("data/olist_orders_dataset.csv")
items = pd.read_csv("data/olist_order_items_dataset.csv")
pay = pd.read_csv("data/olist_order_payments_dataset.csv")
rev = pd.read_csv("data/olist_order_reviews_dataset.csv")
cust = pd.read_csv("data/olist_customers_dataset.csv")
prod = pd.read_csv("data/olist_products_dataset.csv")
sell = pd.read_csv("data/olist_sellers_dataset.csv")
trans = pd.read_csv("data/product_category_name_translation.csv")
geo = pd.read_csv("data/olist_geolocation_dataset.csv")

print("1. Order status counts")
print(orders["order_status"].value_counts())

print("\n2. Orders with no delivery date, by status")
print(orders[orders["order_delivered_customer_date"].isna()]["order_status"].value_counts())

print("\n3. Delivered orders with no delivery date:",
      ((orders["order_status"] == "delivered") & orders["order_delivered_customer_date"].isna()).sum())

print("\n4. Unique customer_id:", cust["customer_id"].nunique(),
      "| unique customer_unique_id:", cust["customer_unique_id"].nunique())

print("\n5. Reviews")
print("   duplicate review_id:", rev["review_id"].duplicated().sum())
print("   orders with more than 1 review:", (rev.groupby("order_id").size() > 1).sum())
print("   orders with no review:", (~orders["order_id"].isin(rev["order_id"])).sum())

print("\n6. Payments")
print("   orders with more than 1 payment row:", (pay.groupby("order_id").size() > 1).sum())
print("   payment_installments = 0:", (pay["payment_installments"] == 0).sum())
print(pay["payment_type"].value_counts())

print("\n7. Items")
print("   orders with more than 1 item:", (items.groupby("order_id").size() > 1).sum())
print("   orders with no items:", (~orders["order_id"].isin(items["order_id"])).sum())
print("   items with unknown product:", (~items["product_id"].isin(prod["product_id"])).sum())
print("   items with unknown seller:", (~items["seller_id"].isin(sell["seller_id"])).sum())

print("\n8. Categories missing from translation file:")
print(sorted(set(prod["product_category_name"].dropna()) - set(trans["product_category_name"])))

print("\n9. Geolocation unique zip prefixes:", geo["geolocation_zip_code_prefix"].nunique())

print("\n10. Delivered before purchase:",
      (pd.to_datetime(orders["order_delivered_customer_date"], errors="coerce")
       < pd.to_datetime(orders["order_purchase_timestamp"], errors="coerce")).sum())