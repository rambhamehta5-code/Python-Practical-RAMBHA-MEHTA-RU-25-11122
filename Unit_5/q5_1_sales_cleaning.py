# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 5
# Question Number: Q5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

def main():
    data = [
        {"Order_ID": "O101", "Date": "2026-01-05", "Region": "North", "Category": "Electronics", "Product": "Mouse", "Units_Sold": 10, "Unit_Price": 600.0},
        {"Order_ID": "O102", "Date": "2026-01-07", "Region": "South", "Category": "Books", "Product": "Python Guide", "Units_Sold": 5, "Unit_Price": 500.0},
        {"Order_ID": "O103", "Date": "2026-01-10", "Region": "East", "Category": "Accessories", "Product": "Laptop Stand", "Units_Sold": np.nan, "Unit_Price": 1200.0},
        {"Order_ID": "O104", "Date": "2026-01-12", "Region": "West", "Category": "Electronics", "Product": "Keyboard", "Units_Sold": 4, "Unit_Price": 2500.0},
        {"Order_ID": "O105", "Date": "2026-01-14", "Region": np.nan, "Category": "Books", "Product": "SQL Basics", "Units_Sold": 8, "Unit_Price": 450.0},
        {"Order_ID": "O106", "Date": "2026-01-15", "Region": "North", "Category": "Electronics", "Product": "Headset", "Units_Sold": 6, "Unit_Price": np.nan},
        {"Order_ID": "O107", "Date": "2026-01-18", "Region": "South", "Category": "Accessories", "Product": "USB Hub", "Units_Sold": 7, "Unit_Price": 1500.0},
        {"Order_ID": "O108", "Date": "2026-01-20", "Region": "East", "Category": "Electronics", "Product": "Webcam", "Units_Sold": 3, "Unit_Price": 1800.0},
        {"Order_ID": "O109", "Date": "2026-01-22", "Region": "West", "Category": "Books", "Product": "Data Science 101", "Units_Sold": 9, "Unit_Price": 700.0},
        {"Order_ID": "O110", "Date": "2026-01-25", "Region": "North", "Category": "Accessories", "Product": "Mouse Pad", "Units_Sold": 15, "Unit_Price": 300.0},
        {"Order_ID": "O111", "Date": "2026-01-27", "Region": "South", "Category": "Electronics", "Product": "Speaker", "Units_Sold": 5, "Unit_Price": 2000.0},
        {"Order_ID": "O112", "Date": "2026-01-28", "Region": "East", "Category": "Books", "Product": "ML Handbook", "Units_Sold": 6, "Unit_Price": 850.0},
        {"Order_ID": "O113", "Date": "2026-01-29", "Region": "West", "Category": "Accessories", "Product": "Cable", "Units_Sold": 20, "Unit_Price": 250.0},
        {"Order_ID": "O114", "Date": "2026-01-30", "Region": "North", "Category": "Electronics", "Product": "Monitor", "Units_Sold": 2, "Unit_Price": 9000.0},
        {"Order_ID": "O115", "Date": "2026-01-31", "Region": "South", "Category": "Books", "Product": "Algorithms", "Units_Sold": 4, "Unit_Price": 950.0},
    ]

    df = pd.DataFrame(data)
    df = pd.concat([df, df.iloc[[0, 3]]], ignore_index=True)

    print("Initial Shape (with duplicates):", df.shape)
    print("Missing Values Before Cleaning:\n", df.isna().sum())

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCleaned Shape:", df.shape)
    print("\nHigh-Value Orders (loc filter: Total_Sales >= 5000):")
    print(df.loc[df["Total_Sales"] >= 5000, ["Order_ID", "Region", "Category", "Product", "Total_Sales"]])

    print("\nFirst 3 Rows (iloc):")
    print(df.iloc[:3, [0, 2, 3, 7]])

    print("\nGrouped Summary by Region & Category:")
    grouped = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
    print(grouped)

    print("\nDescriptive Statistics:")
    print(df.describe())

if __name__ == "__main__":
    main()
