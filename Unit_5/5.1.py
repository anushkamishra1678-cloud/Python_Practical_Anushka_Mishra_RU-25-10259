
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": range(101, 116),
    "Date": pd.date_range("2026-01-01", periods=15),
    "Region": ["North", "South", "East", "West", np.nan,
               "South", "East", "West", "North", "South",
               "East", "West", "North", np.nan, "East"],
    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", np.nan, "Clothing", "Food",
                 "Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", np.nan],
    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Milk", "Tablet", "Shoes", "Wheat", "Laptop",
                "Shirt", "Rice", "Mobile", "Jeans", "Milk"],
    "Units_Sold": [5, 10, np.nan, 8, 12, 15, 6, 9, 20, 4,
                   11, 14, 7, 13, 18],
    "Unit_Price": [50000, 800, 60, np.nan, 1200, 50, 20000,
                   1500, 45, 50000, 800, 60, 25000, 1200, 50]
}

df = pd.DataFrame(data)

# Add two duplicate records
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Sales Data:\n", df)
print("\nOriginal Record Count:", len(df))

# Remove duplicate records
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:\n", df)
print("\nRecords After Removing Duplicates:", len(df))

# Impute missing numerical values using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)
df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Impute missing categorical values using mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)
df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

# Calculate Total Sales using Series arithmetic and index alignment
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\nCleaned Sales Data:\n", df)

# Filter records using loc
print("\nUsing loc:")
print(df.loc[df["Total_Sales"] > 10000,
             ["Order_ID", "Product", "Total_Sales"]])

# Select records using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:5])

# Grouped summary by Region and Category
print("\nRegion-wise Sales Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

print("\nCategory-wise Sales Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

print("\nRegion and Category-wise Summary:")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical description
print("\nStatistical Description:")
print(df.describe())

# Export cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved successfully.")
