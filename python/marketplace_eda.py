
# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 2. LOAD DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "dataset" / "marketplace_sales.csv"

df = pd.read_csv(file_path)

# Convert Order_Date into datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("\nDATASET LOADED SUCCESSFULLY!")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

# ==========================================
# 3. BASIC DATA INFORMATION
# ==========================================

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

# ==========================================
# 4. BASIC STATISTICS
# ==========================================

print("\nNumerical Summary:")
print(df.describe())

# ==========================================
# 5. MARKETPLACE REVENUE ANALYSIS
# ==========================================

marketplace_revenue = df.groupby(
    "Marketplace"
)["Revenue"].sum().sort_values(ascending=False)

print("\nRevenue by Marketplace:")
print(marketplace_revenue)

# ==========================================
# 6. MARKETPLACE ORDER ANALYSIS
# ==========================================

marketplace_orders = df.groupby(
    "Marketplace"
)["Order_ID"].nunique().sort_values(ascending=False)

print("\nOrders by Marketplace:")
print(marketplace_orders)

# ==========================================
# 7. MARKETPLACE PROFIT ANALYSIS
# ==========================================

marketplace_profit = df.groupby(
    "Marketplace"
)["Profit"].sum().sort_values(ascending=False)

print("\nProfit by Marketplace:")
print(marketplace_profit)

# ==========================================
# 8. CATEGORY REVENUE ANALYSIS
# ==========================================

category_revenue = df.groupby(
    "Category"
)["Revenue"].sum().sort_values(ascending=False)

print("\nRevenue by Category:")
print(category_revenue)

# ==========================================
# 9. MONTHLY REVENUE ANALYSIS
# ==========================================

df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_revenue = df.groupby(
    "Month"
)["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

# ==========================================
# 10. ORDER STATUS ANALYSIS
# ==========================================

order_status = df["Order_Status"].value_counts()

print("\nOrder Status:")
print(order_status)

# ==========================================
# 11. REGIONAL REVENUE ANALYSIS
# ==========================================

regional_revenue = df.groupby(
    "Region"
)["Revenue"].sum().sort_values(ascending=False)

print("\nRevenue by Region:")
print(regional_revenue)

# ==========================================
# 12. TOP 10 PRODUCTS
# ==========================================

top_products = df.groupby(
    "Product_Name"
)["Quantity"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Products:")
print(top_products)

# ==========================================
# 13. AVERAGE ORDER VALUE
# ==========================================

delivered_orders = df[df["Order_Status"] == "Delivered"]

aov = delivered_orders.groupby(
    "Marketplace"
)["Revenue"].mean()

print("\nAverage Order Value:")
print(aov)

# ==========================================
# 14. PROFIT MARGIN
# ==========================================

total_revenue = df["Revenue"].sum()
total_profit = df["Profit"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0 else 0
)

print("\nOverall Profit Margin:")
print(round(profit_margin, 2), "%")

# ==========================================
# 15. SAVE ANALYSIS RESULTS
# ==========================================

output_dir = BASE_DIR / "python" / "eda_results"
output_dir.mkdir(parents=True, exist_ok=True)

marketplace_revenue.to_csv(
    output_dir / "marketplace_revenue.csv"
)

marketplace_orders.to_csv(
    output_dir / "marketplace_orders.csv"
)

marketplace_profit.to_csv(
    output_dir / "marketplace_profit.csv"
)

category_revenue.to_csv(
    output_dir / "category_revenue.csv"
)

monthly_revenue.to_csv(
    output_dir / "monthly_revenue.csv"
)

regional_revenue.to_csv(
    output_dir / "regional_revenue.csv"
)

top_products.to_csv(
    output_dir / "top_products.csv"
)

print("\nEDA ANALYSIS COMPLETED!")
print("Results saved in:", output_dir)


# ==========================================
# 16. VISUALIZATION
# ==========================================

sns.set_theme(style="whitegrid")

# Chart 1: Revenue by Marketplace

plt.figure(figsize=(9, 5))

sns.barplot(
    x=marketplace_revenue.index,
    y=marketplace_revenue.values
)

plt.title("Revenue by Marketplace")
plt.xlabel("Marketplace")
plt.ylabel("Revenue (INR)")

plt.tight_layout()

plt.savefig(
    output_dir / "revenue_by_marketplace.png"
)

plt.show()


# Chart 2: Profit by Marketplace

plt.figure(figsize=(9, 5))

sns.barplot(
    x=marketplace_profit.index,
    y=marketplace_profit.values
)

plt.title("Profit by Marketplace")
plt.xlabel("Marketplace")
plt.ylabel("Profit (INR)")

plt.tight_layout()

plt.savefig(
    output_dir / "profit_by_marketplace.png"
)

plt.show()


# Chart 3: Monthly Revenue Trend

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_revenue.index.astype(str),
    monthly_revenue.values,
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    output_dir / "monthly_revenue.png"
)

plt.show()


# Chart 4: Revenue by Category

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_revenue.values,
    y=category_revenue.index
)

plt.title("Revenue by Product Category")
plt.xlabel("Revenue (INR)")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig(
    output_dir / "category_revenue.png"
)

plt.show()


# Chart 5: Order Status Distribution

plt.figure(figsize=(7, 7))

plt.pie(
    order_status.values,
    labels=order_status.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Order Status Distribution")

plt.tight_layout()

plt.savefig(
    output_dir / "order_status.png"
)

plt.show()


print("\nALL CHARTS CREATED SUCCESSFULLY!")
