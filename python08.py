
# Experiment 9: Data Visualization Using Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

# Create retail sales dataset
data = {
    "Date": [
        "2026-01-05", "2026-01-12", "2026-01-18", "2026-01-24",
        "2026-02-03", "2026-02-10", "2026-02-15", "2026-02-22",
        "2026-03-04", "2026-03-11", "2026-03-17", "2026-03-25",
        "2026-04-02", "2026-04-10", "2026-04-18", "2026-04-26",
        "2026-05-05", "2026-05-12", "2026-05-19", "2026-05-27",
        "2026-06-03", "2026-06-11", "2026-06-19", "2026-06-25"
    ],
    "Product": [
        "Laptop", "Phone", "Chair", "Desk",
        "Laptop", "Phone", "Chair", "Desk",
        "Laptop", "Phone", "Chair", "Desk",
        "Laptop", "Phone", "Chair", "Desk",
        "Laptop", "Phone", "Chair", "Desk",
        "Laptop", "Phone", "Chair", "Desk"
    ],
    "Category": [
        "Electronics", "Electronics", "Furniture", "Furniture",
        "Electronics", "Electronics", "Furniture", "Furniture",
        "Electronics", "Electronics", "Furniture", "Furniture",
        "Electronics", "Electronics", "Furniture", "Furniture",
        "Electronics", "Electronics", "Furniture", "Furniture",
        "Electronics", "Electronics", "Furniture", "Furniture"
    ],
    "Region": [
        "North", "South", "East", "West",
        "East", "West", "North", "South",
        "South", "East", "West", "North",
        "West", "North", "South", "East",
        "North", "South", "East", "West",
        "South", "West", "North", "East"
    ],
    "Units_Sold": [
        3, 8, 6, 4, 2, 7, 5, 6,
        4, 9, 8, 5, 3, 6, 7, 4,
        5, 10, 9, 6, 4, 8, 7, 5
    ],
    "Unit_Price": [
        52000, 18000, 3500, 7200,
        52000, 18000, 3500, 7200,
        52000, 18000, 3500, 7200,
        52000, 18000, 3500, 7200,
        52000, 18000, 3500, 7200,
        52000, 18000, 3500, 7200
    ]
}

df = pd.DataFrame(data)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

print("----- RETAIL SALES DATASET -----")
print(df.head())

# Total sales analysis
print("\nTotal Units Sold:", df["Units_Sold"].sum())

print("Total Revenue: Rs.", df["Revenue"].sum())

# Monthly revenue analysis
monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

# Category-wise revenue
category_sales = df.groupby(
    "Category"
)["Revenue"].sum()

print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

# Region-wise revenue
region_sales = df.groupby(
    "Region"
)["Revenue"].sum()

print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Visualization 1: Line Chart
plt.figure(figsize=(9, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o",
    linewidth=2,
    label="Monthly Revenue"
)

plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Visualization 2: Bar Chart
plt.figure(figsize=(8, 5))

category_sales.plot(
    kind="bar",
    color="lightgreen",
    edgecolor="black"
)

plt.title("Category-wise Revenue Comparison")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=0)
plt.grid(axis="y")
plt.tight_layout()
plt.show()

# Visualization 3: Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Region-wise Revenue Distribution")
plt.tight_layout()
plt.show()

# Visualization 4: Scatter Plot
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Units_Sold"],
    df["Revenue"],
    color="red",
    marker="o"
)

plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nData Visualization Completed Successfully!")
