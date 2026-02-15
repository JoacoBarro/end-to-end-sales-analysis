import pandas as pd
import numpy as np
import os

df = pd.read_csv("data/formatted/sales_1000_formatted.csv")

# Fix any remaining 'Unknown' values in key categorical columns
columns_to_fix = ['city', 'payment_method']
for col in columns_to_fix:
    df[col] = df[col].replace('Unknown', 'Other/Unknown')


# Ensure all categorical columns are of type 'category' for better performance
categorical_cols = ['category', 'customer_segment', 'marketing_channel', 'city', 'payment_method']
for col in categorical_cols:
    df[col] = df[col].astype('category')

# Time-based features for seasonality analysis
df['date'] = pd.to_datetime(df['date'], errors='coerce')  # Ensure date is in datetime format
df['day_of_week'] = df['date'].dt.day_name()
df['month_name'] = df['date'].dt.month_name()
df['quarter'] = df['date'].dt.quarter
df['is_weekend'] = (df['date'].dt.dayofweek >= 5).astype(int)

# Customer Loyalty: Count orders per customer and segment them
customer_counts = df['customer_id'].value_counts()
df['customer_order_count'] = df['customer_id'].map(customer_counts)
df['loyalty_segment'] = np.where(df['customer_order_count'] > 5, 'Loyal', 'Regular')

# Profitability Tiering: Categorize margins
def get_margin_tier(margin):
    if margin < 0.2: return 'Low'
    elif margin < 0.5: return 'Medium'
    else: return 'High'

df['margin_tier'] = df['margin'].apply(get_margin_tier)

# Shipping Efficiency: Ratio of shipping cost to total revenue
df['shipping_ratio'] = df['shipping_cost'] / df['total']

# Convert dates back to string format for CSV saving
df['date'] = df['date'].dt.strftime('%Y-%m-%d')

df.to_csv("data/feature_engineering/sales_1000_feature_engineered.csv", index=False)
df.to_excel("data/feature_engineering/sales_1000_feature_engineered.xlsx", index=False)
print("\nFeature engineered data saved to 'data/feature_engineering/sales_1000_feature_engineered.csv'")

