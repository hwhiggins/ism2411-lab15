# Reflection QUestions:
#

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["revenue"] = pd.to_numeric(df["revenue"])

print("DATASET INFORMATION")
print(df.head())
print(df.columns)
print()

print("--- Exercise 1 ---")
region_revenue = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
)
region_revenue = region_revenue.sort_values(
    by="revenue", ascending=False
)

print("Q1: Revenue by Region")
print(region_revenue)
top_region = region_revenue.iloc[0]

print(
    f"Top region: {top_region['region']} generated "
    f"${top_region['revenue']:,.2f} in revenue."
)
plt.figure(figsize=(10, 6))

plt.bar(
    region_revenue["region"],
    region_revenue["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()
plt.close()