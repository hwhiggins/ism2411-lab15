# Reflection QUestions:
# 1. Looking at my four charts, someone can understand the
# main findings by looking at the titles, labels, and data.
# The charts show revenue by region, monthly revenue,
# order size distribution, and monthly revenue by region.
# The titles and labels help make the information clear.

# 2. The three required chart findings are:
# Q1: The [TOP REGION] generated $[AMOUNT] in revenue.
# Q2: Month [PEAK MONTH] generated $[AMOUNT], which was
# [PERCENTAGE]% above average.
# Q3: The distribution was [SKEW TYPE]. The mean was
# $[MEAN] and the median was $[MEDIAN].

# 3. The most difficult part of this lab was learning how
# to group and organize the sales data and create charts.
# I also had to understand how to calculate averages and
# compare regions. This practice will help me with the
# capstone because it uses the same steps.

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
# Business question: Which region generates the most revenue?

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

print("--- Exercise 2 ---")
# Business question: Which month generates the most revenue?

df["month"] = df["order_date"].dt.month
monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)
average_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue
) * 100 if average_revenue != 0 else 0

print("\nQ2: Monthly Revenue")
print(monthly_revenue)

print(
    f"Peak month: Month {peak_month} generated "
    f"${peak_revenue:,.2f}, which is "
    f"{percentage_above_average:.2f}% above the average."
)

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    color="darkgreen",
    linewidth=2
)

plt.xticks(range(1, 13))

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
plt.close()

print("--- Exercise 3 ---")
# Business question: How are order values distributed?

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("\nQ3: Order Size Distribution")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

skewness = df["revenue"].skew()

if skewness > 0.5:
    distribution = "right-skewed"
    interpretation = (
        "The mean can be pulled upward by large orders, "
        "so the median may better represent a typical order."
    )
elif skewness < -0.5:
    distribution = "left-skewed"
    interpretation = (
        "The mean can be pulled downward by smaller orders, "
        "so the median may better represent a typical order."
    )
else:
    distribution = "approximately symmetric"
    interpretation = (
        "The mean and median should be relatively similar, "
        "so either can help describe a typical order."
    )

print(f"The distribution is {distribution}. {interpretation}")

plt.figure(figsize=(10, 6))

plt.hist(
    df["revenue"],
    bins=20,
    color="cornflowerblue",
    edgecolor="black"
)

plt.title("Distribution of Order Sizes")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.show()
plt.close()

print("--- Exercise 4 ---")
# Business question: How does monthly revenue differ by region?
# Chart choice: A line chart makes it easy to compare trends
# across regions over the course of the year.

regional_monthly = (
    df.groupby(["month", "region"])["revenue"]
    .sum()
    .unstack(fill_value=0)
    .reindex(range(1, 13), fill_value=0)
)

print("\nQ4: Monthly Revenue by Region")
print(regional_monthly)

plt.figure(figsize=(12, 7))

for region in regional_monthly.columns:
    plt.plot(
        regional_monthly.index,
        regional_monthly[region],
        marker="o",
        label=region
    )

plt.xticks(range(1, 13))

plt.title("Monthly Revenue Trends by Region")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.legend(title="Region")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()
plt.close()

print("--- Exercise 5 ---")
# Recreate Q1 using Seaborn instead of Matplotlib.
# Difference: Seaborn provides a different visual style and
# makes it easy to create charts directly from DataFrames.

plt.figure(figsize=(10, 6))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="cornflowerblue"
)

plt.title("Revenue by Region - Seaborn Version")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_seaborn_version.png")
plt.show()
plt.close()

print("--- Exercise 6 ---")
# Business question: Which region has the most orders and
# the highest average order value?

if "order_id" in df.columns:
    order_counts = df.groupby("region")["order_id"].nunique()
else:
    order_counts = df.groupby("region").size()

region_summary = (
    df.groupby("region")
    .agg(total_revenue=("revenue", "sum"))
    .join(order_counts.rename("order_count"))
    .reset_index()
)
region_summary["average_order_value"] = (
    region_summary["total_revenue"] /
    region_summary["order_count"]
)

print("\nQ6: Multiple Aggregations")
print(region_summary)

# Find region with most orders
most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]
highest_aov = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print(
    f"Region with the most orders: {most_orders['region']} "
    f"({most_orders['order_count']} orders)"
)

print(
    f"Region with the highest average order value: "
    f"{highest_aov['region']} "
    f"(${highest_aov['average_order_value']:,.2f})"
)

# Use the two results printed above to identify the region with 
# the most orders and the region with the highest average order value.

print("--- Exercise 7 ---")

# Each chart has a section comment and a business question
<<<<<<< HEAD
# above it to explain what the chart is showing.
=======
# above it to explain what the chart is showing.
>>>>>>> 7d48e260aec610636a40aa101f19f99d52a510ac
