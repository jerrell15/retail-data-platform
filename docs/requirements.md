# \# Requirements

# 

# \## Business context

# 

# Olist is a Brazilian e-commerce company that creates a connection between small and medium-sized businesses with customers via the biggest online marketplaces. Merchants rely on Olist's selling platform, payments and shipping functionalities rather than creating their own online shops. The primary actors are customers looking for and purchasing products, sellers are those who set up products on the platform and complete orders, and internal managers who manage operations, logistics, and growth. Using platform information, managers can identify product categories that bring in money, the areas in which deliveries are delayed, and the reasons for a poor rating. These insights help in seller onboarding, carrier partnership, marketing budgets, and the delivery experience. This project creates a data warehouse to transform Olist's raw data of orders, payments, delivery and reviews into a trusted single model for all the above decisions.

# 

# \## User stories

# 

# | # | Title | Story |

# |---|---|---|

# | 1 | Delivery performance by region | As a logistics manager, I want to compare estimated and actual delivery dates by customer state so that I can identify the causes of delays and negotiate with carriers. |

# | 2 | Monthly sales by category | As a sales manager, I want monthly revenue and order volume by product category so that I can direct marketing budget to the best-selling products. |

# | 3 | Low reviews vs. delivery | As a customer support manager, I want to see low review scores alongside delivery time and order status so that I can tell whether poor ratings coincide with late deliveries. |

# | 4 | Seller fulfilment monitoring | As a seller operations manager, I want to monitor each seller's fulfilment speed and cancellation rate so that I can flag underperforming sellers early. |

# | 5 | Payment method analysis | As a finance analyst, I want the distribution of payment methods and instalment counts by order so that I can understand payment preferences and plan cash flow. |

# | 6 | Customers and orders by location | As a regional growth manager, I want customer counts and order value by state and city so that I can choose where to recruit new sellers. |

# | 7 | Repeat customer rate | As a product manager, I want repeat-customer rates by segment so that I can measure the effectiveness of retention strategies. |

# 

# \## KPIs

# 

# | # | KPI | Definition | Source columns | Supports story |

# |---|---|---|---|---|

# | 1 | Total Revenue | Sum of item prices (excluding freight) for delivered orders | order\_items.price, orders.order\_status | 2, 6 |

# | 2 | Average Order Value (AOV) | Total revenue divided by the number of distinct delivered orders | order\_items.price, orders.order\_id | 2, 6 |

# | 3 | Average Delivery Time (days) | Average days between purchase and delivery to the customer, for delivered orders | order\_purchase\_timestamp, order\_delivered\_customer\_date | 1 |

# | 4 | Late Delivery Rate | Delivered orders where the actual delivery date is after the estimated date, divided by all delivered orders | order\_delivered\_customer\_date, order\_estimated\_delivery\_date | 1, 3 |

# | 5 | Average Review Score | Average of review scores (1 to 5), also split by on-time vs. late orders | order\_reviews.review\_score | 3 |

# | 6 | Repeat Customer Rate | Unique customers (customer\_unique\_id) with 2 or more orders, divided by all unique customers | customers.customer\_unique\_id | 7 |

# 

# \## Notes and assumptions

# 

# \- Revenue excludes freight. Freight is a shipping cost, not product sales.

# \- Only delivered orders count for revenue, AOV, delivery time and late rate.

# \- KPI 4 needs both dates to be non-null. Orders with a missing delivery date are excluded and logged as a data quality issue.

# \- KPI 5 uses the most recent review per order, because some orders have more than one.

# \- KPI 6 uses customer\_unique\_id, not customer\_id, because customer\_id is generated per order.

