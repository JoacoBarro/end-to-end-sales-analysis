import pandas as pd
import matplotlib as plt
import numpy as np

df_original = pd.read_csv("data/raw/sales_1000.csv")

# First view of the data
print("\n -------------------------------------------------------------- \n")
print(df_original.shape)
print("\n -------------------------------------------------------------- \n")
print(df_original.info())
print("\n -------------------------------------------------------------- \n")
print(df_original.describe())
print("\n -------------------------------------------------------------- \n")
print(df_original.head())
print("\n -------------------------------------------------------------- \n")
print(df_original.isnull().sum())
print("\n -------------------------------------------------------------- \n")
print(df_original.isna().mean() * 100)
print("\n -------------------------------------------------------------- \n")
print(df_original[df_original['discount'].isna()].head())
print("\n -------------------------------------------------------------- \n") 
print(df_original.duplicated().sum())
print("\n -------------------------------------------------------------- \n") 
print(df_original['unit_price'].hist())
print(df_original['quantity'].hist())
print(df_original['total'].hist())
print("\n -------------------------------------------------------------- \n") 
print(df_original['unit_price'].sort_values(ascending=False).head())

# Grouped Analysis  
# Sales by Category
print("\n -------------------------------------------------------------- \n") 
print(df_original.groupby('category')['total'].mean())
print(df_original.groupby('category')['total'].sum())
# Sales by City
print("\n -------------------------------------------------------------- \n") 
print(df_original.groupby('city')['total'].sum().sort_values(ascending=False))
# Average Rating per Category
print("\n -------------------------------------------------------------- \n") 
print(df_original.groupby('category')['rating'].mean())

print("\n -------------------------------------------------------------- \n") 
df_original['date'] = pd.to_datetime(df_original['date'])
df_original['month'] = df_original['date'].dt.month
# Sales by Month
print(df_original.groupby('month')['total'].sum())

# Logical Consistency Checks
print("\n -------------------------------------------------------------- \n")
print("Quantity <= 0:", (df_original['quantity'] <= 0).sum())
print("Unit Price <= 0:", (df_original['unit_price'] <= 0).sum())
print("Discount > 1:", (df_original['discount'] > 1).sum())