import pandas as pd
import numpy as np
import sqlite3
from faker import Faker
import random

fake = Faker('en_IN')
np.random.seed(42)
random.seed(42)

print("Generating realistic Indian e-commerce data...")

# 1. Customers Table (500 customers)
cities = ['Bengaluru', 'Hyderabad', 'Mumbai', 'Delhi', 'Chennai', 'Pune', 'Kolkata']
customers = pd.DataFrame({
    'customer_id': [f'C{1000+i}' for i in range(500)],
    'name': [fake.name() for _ in range(500)],
    'city': np.random.choice(cities, 500),
    'signup_date': pd.date_range(start='2024-01-01', periods=500, freq='D')
})

# 2. Products Table (30 products)
categories = {
    'Electronics': (2000, 15000, 0.35),
    'Fashion': (500, 3000, 0.50),
    'Home & Kitchen': (400, 4000, 0.40),
    'Beauty': (200, 1500, 0.60)
}
products_list = []
p_id = 1
for cat, (min_p, max_p, cost_ratio) in categories.items():
    for _ in range(8):
        selling_price = random.randint(min_p, max_p)
        cost_price = int(selling_price * (1 - cost_ratio))
        products_list.append({
            'product_id': f'P{100+p_id}',
            'product_name': f'{cat} Item {p_id}',
            'category': cat,
            'cost_price': cost_price,
            'selling_price': selling_price
        })
        p_id += 1
products = pd.DataFrame(products_list)

# 3. Orders Table (5,000 orders)
n_orders = 5000
orders = pd.DataFrame({
    'order_id': [f'ORD{10000+i}' for i in range(n_orders)],
    'order_date': np.random.choice(pd.date_range('2025-01-01', '2025-12-31'), n_orders),
    'customer_id': np.random.choice(customers['customer_id'], n_orders),
    'product_id': np.random.choice(products['product_id'], n_orders),
    'quantity': np.random.choice([1, 2, 3], n_orders, p=[0.7, 0.2, 0.1]),
    'discount_pct': np.random.choice([0, 0.05, 0.10, 0.20, 0.30], n_orders, p=[0.3, 0.2, 0.25, 0.15, 0.1]),
    'shipping_cost': np.random.choice([40, 60, 80, 120], n_orders)
})

# 4. Returns Table (approx 18% return rate)
return_reasons = ['Damaged Product', 'Size Issue', 'Late Delivery', 'Quality Not As Expected', 'Changed Mind']
returned_orders = orders.sample(frac=0.18, random_state=42).copy()
returns = pd.DataFrame({
    'return_id': [f'RET{5000+i}' for i in range(len(returned_orders))],
    'order_id': returned_orders['order_id'].values,
    'return_reason': np.random.choice(return_reasons, len(returned_orders), p=[0.25, 0.30, 0.15, 0.20, 0.10]),
    'return_shipping_cost': 90  # Reverse pickup cost
})

# Save to SQLite Database
conn = sqlite3.connect('ecommerce.db')
customers.to_sql('customers', conn, if_exists='replace', index=False)
products.to_sql('products', conn, if_exists='replace', index=False)
orders.to_sql('orders', conn, if_exists='replace', index=False)
returns.to_sql('returns', conn, if_exists='replace', index=False)
conn.close()

# Also save as CSVs (Easy backup for Power BI)
customers.to_csv('customers.csv', index=False)
products.to_csv('products.csv', index=False)
orders.to_csv('orders.csv', index=False)
returns.to_csv('returns.csv', index=False)

print("SUCCESS! ecommerce.db and CSV files created in your folder.")