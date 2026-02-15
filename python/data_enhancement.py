import pandas as pd
import numpy as np
np.random.seed(42)

# We use the already clened data as a base to create the enhanced dataset with new features. This ensures that the enhancements are built on top of a clean and consistent dataset, allowing us to focus on adding value through new insights and features without worrying about data quality issues.
df = pd.read_csv("data/cleaned/sales_1000_cleaned.csv")

# ------------------------------------- NEW FEATURES ------------------------------------- 
# PROFITABILITY METRICS
# Cost between 40% and 80% of unit_price
df["unit_cost"] = df["unit_price"] * np.random.uniform(0.4, 0.8, len(df))
df["unit_cost"] = df["unit_cost"].round(2)
df["profit"] = df["total"] - (df["unit_cost"] * df["quantity"])
df["profit"] = df["profit"].round(2)
df["margin"] = (df["profit"] / df["total"]).round(3)

# COSTUMER BEHAVIOR
customer_avg_spend = df.groupby("customer_id")["total"].transform("mean")

df["customer_segment"] = "Budget"  # default
# Premium customers
df.loc[customer_avg_spend > 700, "customer_segment"] = "Premium"
# Corporate customers (large orders)
df.loc[df["quantity"] >= 4, "customer_segment"] = "Corporate"
# Student (low spending + Education category purchases)
student_condition = (customer_avg_spend < 200) & (df["category"] == "Education")
df.loc[student_condition, "customer_segment"] = "Student"

# MARKETING INSIGHTS
# Assign marketing channels with a realistic distribution
channels = ["Organic", "Paid Ads", "Email", "Social Media", "Referral"]
df["marketing_channel"] = np.random.choice(
    channels,
    size=len(df),
    p=[0.40, 0.25, 0.15, 0.15, 0.05]  # realistic distribution
)

# Map marketing channels to estimated costs
channel_cost_map = {
    "Organic": 5,
    "Paid Ads": 25,
    "Email": 8,
    "Social Media": 12,
    "Referral": 10
}
# Create channel_cost feature based on marketing_channel
df["channel_cost"] = df["marketing_channel"].map(channel_cost_map)
# Calculate ROI
df["roi"] = (df["profit"] - df["channel_cost"]) / df["channel_cost"]
df["roi"] = df["roi"].round(2)

# OPERATIONAL COLUMNS
# Map cities to estimated delivery times (in days)
city_delivery_base = {
    "Madrid": 2,
    "Barcelona": 3,
    "Valencia": 3,
    "Seville": 4,
    "Bilbao": 4,
    "Zaragoza": 3,
    "Malaga": 5
}
# Create delivery_time_days feature based on city
df["delivery_time_days"] = df["city"].map(city_delivery_base)
# Add some random variation to delivery times to simulate real-world conditions
df["delivery_time_days"] += np.random.randint(0, 4, len(df))
df["delivery_time_days"].fillna(df["delivery_time_days"].mean().round(2), inplace=True)  # Fill any missing values with the mean

# If delivery > 5 days, slightly reduce rating
delay_condition = df["delivery_time_days"] > 5
df.loc[delay_condition, "rating"] = df.loc[delay_condition, "rating"] - 1
# Ensure rating stays between 1 and 5
df["rating"] = df["rating"].clip(1, 5)

# Returned Flag
df["returned"] = False
return_condition = (
    (df["rating"] <= 2) |
    (df["delivery_time_days"] > 6) |
    (df["category"] == "Clothing")
)
# Customers with low ratings, long delivery times, or in the Clothing category are more likely to return products
df.loc[return_condition, "returned"] = np.random.choice(
    [True, False],
    size=return_condition.sum(),
    p=[0.4, 0.6]
)

# COSTUMER SATISFACTION ENHANCERS
# Base review length between 10–50 words
df["review_text_length"] = np.random.randint(10, 50, len(df))
# Customers with extreme ratings (1 or 5) tend to write longer reviews, so we add some random length to those
extreme_rating = (df["rating"] == 1) | (df["rating"] == 5)
df.loc[extreme_rating, "review_text_length"] += np.random.randint(20, 60, extreme_rating.sum())
# Customers who returned products also tend to write longer reviews, so we add some random length to those as well
df.loc[df["returned"], "review_text_length"] += np.random.randint(30, 80, df["returned"].sum())

# Save the enhanced dataset
df.to_csv("data/enhanced/sales_1000_enhanced.csv", index=False)
df.to_excel("data/enhanced/sales_1000_enhanced.xlsx", index=False)
print("\nEnhanced data saved to 'data/enhanced/sales_1000_enhanced.csv'")

print("Missing values after cleaning:")
print(df.isnull().sum())