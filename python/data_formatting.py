import pandas as pd

df = pd.read_csv("data/enhanced/sales_1000_enhanced.csv")

# Replace the original column with 1/0:
df['returned'] = df['returned'].astype(int)

# Format the date column to a consistent format (YYYY-MM-DD)
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['date'] = df['date'].dt.strftime('%Y-%m-%d')

# Convert categorical columns to category dtype for better performance
df['category'] = df['category'].astype('category')

df.to_csv("data/formatted/sales_1000_formatted.csv", index=False)
df.to_excel("data/formatted/sales_1000_formatted.xlsx", index=False)
print("\nFormatted data saved to 'data/formatted/sales_1000_formatted.csv'")