import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

cities = ["Madrid", "Barcelona", "Valencia", "Seville", "Bilbao", "Zaragoza", "Malaga"]
categories = ["Electronics", "Home", "Clothing", "Accessories", "Education", "Gaming"]

products = {
    "Electronics": ["Laptop", "Smartphone", "Tablet", "Headphones", "Monitor", "Keyboard", "Mouse", "Camera"],
    "Home": ["Sofa", "Lamp", "Coffee Maker", "Desk", "Chair", "Vacuum Cleaner"],
    "Clothing": ["Jacket", "T-Shirt", "Pants", "Sneakers", "Hoodie"],
    "Accessories": ["Watch", "Backpack", "Glasses", "Belt"],
    "Education": ["Book", "Notebook", "Calculator", "Pen"],
    "Gaming": ["Gaming Chair", "Controller", "Gaming Headset", "Mechanical Keyboard"]
}

payment_methods = ["Card", "Cash", "Bank Transfer", "PayPal"]
customers = [f"Customer_{i}" for i in range(1, 201)]
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

data = []

for i in range(1, n + 1):
    category = np.random.choice(categories)
    product = np.random.choice(products[category])
    quantity = np.random.randint(1, 6)
    unit_price = np.random.randint(10, 1000)
    discount = np.random.choice([0, 0.05, 0.10, 0.15, 0.20])
    shipping_cost = np.random.randint(3, 30)
    rating = np.random.randint(1, 6)

    data.append([
        i,
        np.random.choice(dates),
        np.random.randint(100, 300),
        np.random.choice(customers),
        np.random.choice(cities),
        product,
        category,
        quantity,
        unit_price,
        discount,
        np.random.choice(payment_methods),
        shipping_cost,
        rating
    ])

df = pd.DataFrame(data, columns=[
    "sale_id", "date", "customer_id", "customer_name", "city",
    "product", "category", "quantity", "unit_price",
    "discount", "payment_method", "shipping_cost", "rating"
])

# Calculate total sale amount
df["total"] = (df["quantity"] * df["unit_price"]) * (1 - df["discount"]) + df["shipping_cost"]

# -----------------------------
# ADD MISSING VALUES (NaN)
# -----------------------------
def add_nans(column, percent):
    n_nan = int(len(df) * percent)
    idx = np.random.choice(df.index, n_nan, replace=False)
    df.loc[idx, column] = np.nan

add_nans("customer_name", 0.03)     # 3% missing customer names
add_nans("city", 0.02)              # 2% missing cities
add_nans("payment_method", 0.05)    # 5% missing payment methods
add_nans("rating", 0.07)            # 7% missing ratings
add_nans("discount", 0.04)          # 4% missing discounts
add_nans("shipping_cost", 0.03)     # 3% missing shipping costs

# Recalculate total (because NaNs may affect it)
df["total"] = (df["quantity"] * df["unit_price"]) * (1 - df["discount"]) + df["shipping_cost"]

# Save as CSV
df.to_csv("data/raw/sales_1000.csv", index=False)
df.to_excel("data/raw/sales_1000.xlsx", index=False)

print(df.head())
print("\nMissing values per column:")
print(df.isna().sum())

print("\nFile saved as: sales_1000.csv")
