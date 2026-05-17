import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# Generate 1000 sales records
num_records = 1000

# Dates over the last 1 year
start_date = datetime.today() - timedelta(days=365)
dates = [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(num_records)]

# Data lists
regions = ['North', 'South', 'East', 'West']
products = ['Laptop', 'Smartphone', 'Tablet', 'Monitor', 'Keyboard']
categories = {'Laptop': 'Electronics', 'Smartphone': 'Electronics', 'Tablet': 'Electronics', 'Monitor': 'Accessories', 'Keyboard': 'Accessories'}
prices = {'Laptop': 1000, 'Smartphone': 700, 'Tablet': 300, 'Monitor': 200, 'Keyboard': 50}

sales_regions = np.random.choice(regions, num_records)
sales_products = np.random.choice(products, num_records)
quantities = np.random.randint(1, 6, num_records)

data = []
for i in range(num_records):
    product = sales_products[i]
    price = prices[product]
    data.append({
        'Order_ID': 10000 + i,
        'Date': dates[i].strftime('%Y-%m-%d'),
        'Region': sales_regions[i],
        'Category': categories[product],
        'Product': product,
        'Quantity': quantities[i],
        'Unit_Price': price,
        'Total_Sales': quantities[i] * price
    })

df = pd.DataFrame(data)
df = df.sort_values(by='Date')
df.to_csv('sales_data.csv', index=False)

print("sales_data.csv generated successfully with 1000 records.")
