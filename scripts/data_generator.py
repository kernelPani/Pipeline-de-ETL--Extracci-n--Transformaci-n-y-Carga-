import polars as pl
import random
from datetime import datetime, timedelta
import os

def generate_mock_data(num_records=100, filename="data/raw/sales_2026-01-12.csv"):
    products = [
        {"id": "P001", "name": "Laptop Pro", "category": "Electronics", "price": 1200.0},
        {"id": "P002", "name": "Smartphone X", "category": "Electronics", "price": 800.0},
        {"id": "P003", "name": "Coffee Maker", "category": "Home", "price": 150.0},
        {"id": "P004", "name": "Gaming Chair", "category": "Furniture", "price": 300.0},
        {"id": "P005", "name": "Desk Lamp", "category": "Home", "price": 45.0},
    ]
    
    data = []
    base_date = datetime(2026, 1, 12)
    
    for i in range(num_records):
        product = random.choice(products)
        quantity = random.randint(1, 5)
        # Randomly introduce some inconsistencies
        record = {
            "transaction_id": f"T{1000 + i}",
            "date": (base_date + timedelta(minutes=random.randint(0, 1439))).strftime("%Y-%m-%d %H:%M:%S"),
            "product_id": product["id"] if random.random() > 0.05 else None, # 5% null product_id
            "product_name": product["name"],
            "category": product["category"],
            "unit_price": product["price"] if random.random() > 0.05 else -10.0, # 5% invalid price
            "quantity": quantity,
            "total_amount": product["price"] * quantity,
            "customer_id": f"C{random.randint(1, 50)}"
        }
        data.append(record)
        
    df = pl.DataFrame(data)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    df.write_csv(filename)
    print(f"Generated {num_records} records into {filename}")

if __name__ == "__main__":
    generate_mock_data()
