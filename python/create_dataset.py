import pandas as pd
import numpy as np
import random
from pathlib import Path

# ==========================================
# 1. SET RANDOM SEED
# ==========================================

np.random.seed(42)
random.seed(42)

# ==========================================
# 2. PROJECT FOLDER
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
DATASET_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 3. MARKETPLACES
# ==========================================

marketplaces = ["Amazon", "Flipkart", "Nykaa"]

marketplace_weights = [0.40, 0.35, 0.25]

# ==========================================
# 4. PRODUCT INFORMATION
# ==========================================

products = [
    ("Laptop", "Electronics", 45000, 75000, 0.72),
    ("Smartphone", "Electronics", 12000, 45000, 0.75),
    ("Headphones", "Electronics", 800, 5000, 0.65),
    ("Smart Watch", "Electronics", 1500, 8000, 0.65),
    ("T-Shirt", "Fashion", 300, 1500, 0.55),
    ("Jeans", "Fashion", 700, 2500, 0.55),
    ("Shoes", "Fashion", 900, 4000, 0.60),
    ("Handbag", "Fashion", 800, 5000, 0.55),
    ("Face Wash", "Skincare", 150, 700, 0.45),
    ("Moisturizer", "Skincare", 250, 1200, 0.45),
    ("Sunscreen", "Skincare", 250, 1000, 0.45),
    ("Serum", "Beauty", 300, 1800, 0.45),
    ("Lipstick", "Beauty", 200, 1200, 0.40),
    ("Foundation", "Beauty", 300, 1800, 0.45),
    ("Shampoo", "Personal Care", 150, 800, 0.50),
    ("Perfume", "Personal Care", 500, 3000, 0.50),
    ("Kitchen Mixer", "Home & Kitchen", 1500, 6000, 0.65),
    ("Cookware Set", "Home & Kitchen", 700, 3500, 0.60)
]

# ==========================================
# 5. REGIONS
# ==========================================

regions = [
    "North India",
    "South India",
    "East India",
    "West India",
    "Central India"
]

# ==========================================
# 6. GENERATE 10,000 ORDERS
# ==========================================

number_of_orders = 10000

data = []

start_date = pd.Timestamp("2025-01-01")
end_date = pd.Timestamp("2025-12-31")

date_range = pd.date_range(start_date, end_date, freq="D")

for i in range(1, number_of_orders + 1):

    # Order ID
    order_id = f"ORD{i:05d}"

    # Customer ID
    customer_id = f"CUST{random.randint(1, 3000):05d}"

    # Marketplace
    marketplace = random.choices(
        marketplaces,
        weights=marketplace_weights,
        k=1
    )[0]

    # Select product
    product = random.choice(products)

    product_name = product[0]
    category = product[1]
    min_price = product[2]
    max_price = product[3]
    cost_ratio = product[4]

    # Generate price and quantity
    unit_price = round(
        random.uniform(min_price, max_price), 2
    )

    quantity = random.randint(1, 4)

    # Calculate gross amount
    gross_amount = round(unit_price * quantity, 2)

    # Discount
    discount_percent = random.randint(0, 30)

    discount_amount = round(
        gross_amount * discount_percent / 100, 2
    )

    # Order value after discount
    order_value = round(
        gross_amount - discount_amount, 2
    )

    # Product cost
    unit_cost = round(unit_price * cost_ratio, 2)

    total_cost = round(unit_cost * quantity, 2)

    # Order status
    order_status = random.choices(
        ["Delivered", "Cancelled", "Returned"],
        weights=[0.88, 0.07, 0.05],
        k=1
    )[0]

    # Recognized revenue:
    # Only delivered orders count as sales.
    if order_status == "Delivered":
        revenue = order_value
        cost = total_cost
        profit = round(revenue - cost, 2)
    else:
        revenue = 0
        cost = 0
        profit = 0

    # Order date
    order_date = random.choice(date_range)

    # Region
    region = random.choice(regions)

    # Payment method
    payment_method = random.choice([
        "UPI",
        "Credit Card",
        "Debit Card",
        "Cash on Delivery",
        "Net Banking"
    ])

    # Append order
    data.append([
        order_id,
        order_date,
        marketplace,
        customer_id,
        product_name,
        category,
        quantity,
        unit_price,
        gross_amount,
        discount_percent,
        discount_amount,
        order_value,
        unit_cost,
        cost,
        revenue,
        profit,
        order_status,
        region,
        payment_method
    ])

# ==========================================
# 7. CREATE DATAFRAME
# ==========================================

columns = [
    "Order_ID",
    "Order_Date",
    "Marketplace",
    "Customer_ID",
    "Product_Name",
    "Category",
    "Quantity",
    "Unit_Price",
    "Gross_Amount",
    "Discount_Percent",
    "Discount_Amount",
    "Order_Value",
    "Unit_Cost",
    "Cost",
    "Revenue",
    "Profit",
    "Order_Status",
    "Region",
    "Payment_Method"
]

df = pd.DataFrame(data, columns=columns)

# ==========================================
# 8. FORMAT DATA
# ==========================================

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

money_columns = [
    "Unit_Price",
    "Gross_Amount",
    "Discount_Amount",
    "Order_Value",
    "Unit_Cost",
    "Cost",
    "Revenue",
    "Profit"
]

df[money_columns] = df[money_columns].round(2)

# ==========================================
# 9. EXPORT CSV AND EXCEL
# ==========================================

csv_path = DATASET_DIR / "marketplace_sales.csv"
excel_path = DATASET_DIR / "marketplace_sales.xlsx"

df.to_csv(csv_path, index=False)

df.to_excel(excel_path, index=False)

# ==========================================
# 10. DISPLAY RESULTS
# ==========================================

print("\nDATASET CREATED SUCCESSFULLY!")

print("\nDataset Shape:")
print(df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nMarketplace Distribution:")
print(df["Marketplace"].value_counts())

print("\nOrder Status Distribution:")
print(df["Order_Status"].value_counts())

print("\nTotal Revenue:")
print(round(df["Revenue"].sum(), 2))

print("\nFiles Saved:")
print(csv_path)
print(excel_path)

# ==========================================
# 11. DATA QUALITY CHECKS
# ==========================================

print("\n--- DATA QUALITY CHECKS ---")

print("Rows and Columns:", df.shape)

print("Duplicate Order IDs:",
      df["Order_ID"].duplicated().sum())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMarketplaces:")
print(df["Marketplace"].unique())

print("\nOrder Status:")
print(df["Order_Status"].value_counts())

print("\nRevenue Validation:")
print(
    (df.loc[df["Order_Status"] != "Delivered", "Revenue"] == 0).all()
)

print("\nTotal Revenue: ₹",
      round(df["Revenue"].sum(), 2))