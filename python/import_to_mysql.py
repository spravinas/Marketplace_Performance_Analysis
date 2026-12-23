
import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

# ==========================================
# 1. PROJECT PATH
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = BASE_DIR / "dataset" / "marketplace_sales.csv"

# ==========================================
# 2. MYSQL CONNECTION
# ==========================================

print("Connecting to MySQL...")

password = getpass("Enter MySQL root password: ")

conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password=password
)

cursor = conn.cursor()

print("MySQL Connected Successfully!")

# ==========================================
# 3. CREATE DATABASE
# ==========================================

cursor.execute(
    "CREATE DATABASE IF NOT EXISTS marketplace_analysis"
)

cursor.execute("USE marketplace_analysis")

# ==========================================
# 4. CREATE TABLE
# ==========================================

create_table_query = """
CREATE TABLE IF NOT EXISTS marketplace_sales (
    Order_ID VARCHAR(20),
    Order_Date DATE,
    Marketplace VARCHAR(50),
    Customer_ID VARCHAR(20),
    Product_Name VARCHAR(100),
    Category VARCHAR(100),
    Quantity INT,
    Unit_Price DECIMAL(12,2),
    Gross_Amount DECIMAL(12,2),
    Discount_Percent INT,
    Discount_Amount DECIMAL(12,2),
    Order_Value DECIMAL(12,2),
    Unit_Cost DECIMAL(12,2),
    Cost DECIMAL(12,2),
    Revenue DECIMAL(12,2),
    Profit DECIMAL(12,2),
    Order_Status VARCHAR(30),
    Region VARCHAR(50),
    Payment_Method VARCHAR(50)
)
"""

cursor.execute(create_table_query)

print("Table Created Successfully!")

# ==========================================
# 5. LOAD CSV DATA
# ==========================================

df = pd.read_csv(CSV_FILE)

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"]
).dt.date

print("CSV Loaded Successfully!")
print("Dataset Shape:", df.shape)

# ==========================================
# 6. PREPARE DATA
# ==========================================

df = df.astype(object).where(pd.notna(df), None)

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

placeholders = ", ".join(["%s"] * len(columns))

column_names = ", ".join(columns)

insert_query = f"""
INSERT INTO marketplace_sales
({column_names})
VALUES ({placeholders})
"""

# ==========================================
# 7. IMPORT DATA INTO MYSQL
# ==========================================

cursor.execute("TRUNCATE TABLE marketplace_sales")

records = list(
    df[columns].itertuples(index=False, name=None)
)

batch_size = 1000

for start in range(0, len(records), batch_size):

    batch = records[start:start + batch_size]

    cursor.executemany(insert_query, batch)

    conn.commit()

    print(
        f"Imported {min(start + batch_size, len(records))} "
        f"of {len(records)} records"
    )

# ==========================================
# 8. VERIFY IMPORT
# ==========================================

cursor.execute(
    "SELECT COUNT(*) FROM marketplace_sales"
)

total_records = cursor.fetchone()[0]

print("\nIMPORT COMPLETED SUCCESSFULLY!")

print("Total Records Imported:", total_records)

# ==========================================
# 9. CLOSE CONNECTION
# ==========================================

cursor.close()
conn.close()

print("MySQL Connection Closed.")
