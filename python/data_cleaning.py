import pandas as pd

# Load the data
df = pd.read_csv('data/raw/sales_1000.csv')

print("Original data shape:", df.shape)
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Replace missing values in discount column with 0
df['discount'] = df['discount'].fillna(0)

# Replace missing values in customer_name column with "Unknown"
df['customer_name'] = df['customer_name'].fillna("Unknown")

# Replace missing values in city column with "Unknown"
df['city'].fillna("Unknown", inplace=True)

# Replace missing values in payment_method column with "Unknown"
df['payment_method'].fillna("Unknown", inplace=True)

# Replace missing values in rating column with the median rating of the respective category
df['rating'] = df.groupby('category')['rating'].transform(
    lambda x: x.fillna(x.median())
)

# Replace missing values in shipping_cost column with the median shipping cost of the respective city
df['shipping_cost'] = df.groupby('city')['shipping_cost'].transform(
    lambda x: x.fillna(x.median())
)

# Recalculate total column based on quantity, unit_price, discount, and shipping_cost
df['total'] = (df['quantity'] * df['unit_price']) * (1 - df['discount']) + df['shipping_cost']

print("\n" + "="*50)
print("Missing values after cleaning:")
print(df.isnull().sum())

df.to_csv('data/cleaned/sales_1000_cleaned.csv', index=False)
df.to_excel('data/cleaned/sales_1000_cleaned.xlsx', index=False)
print("\nCleaned data saved to 'data/cleaned/sales_1000_cleaned.csv'")