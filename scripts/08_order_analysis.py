
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "output" / "cleaned_data.xlsx"

reporting_year = 2018

sales_df = pd.read_excel(DATA_FILE)

sales_df["Order Date"] = pd.to_datetime(sales_df["Order Date"])

filtered_df = sales_df[sales_df["Year"] == reporting_year]

# Create one row per unique order
order_level = (
    filtered_df
    .groupby("Order ID")
    .agg(
        Sales=("Sales", "sum"),
        Region=("Region", "first"),
        City=("City", "first"),
        Year=("Year", "first"),
        Quarter=("Quarter", "first"),
        Month=("Month", "first")
    )
    .reset_index()
)

# Average Order Value by Region
aov_region = (
    order_level.groupby("Region")["Sales"]
    .mean()
    .reset_index(name="Average Order Value")
    .sort_values(by="Average Order Value", ascending=False)
)

print("AOV by Region")
print(aov_region)

# Average Order Value by City
aov_city = (
    order_level.groupby("City")["Sales"]
    .mean()
    .reset_index(name="Average Order Value")
    .sort_values(by="Average Order Value", ascending=False)
)

print("AOV by City")
print(aov_city.head(20))

# Average Order Value by Month
aov_month = (
    order_level.groupby("Month")["Sales"]
    .mean()
    .reset_index(name="Average Order Value")
    .sort_values(by="Month")
)

print("AOV by Month")
print(aov_month)

# Average Order Value by Quarter
aov_quarter = (
    order_level.groupby("Quarter")["Sales"]
    .mean()
    .reset_index(name="Average Order Value")
    .sort_values(by="Quarter")
)

print("AOV by Quarter")
print(aov_quarter)

# Orders per Customer by Region
orders_customer_region = (
    filtered_df.groupby("Region")
    .agg(
        Orders=("Order ID", "nunique"),
        Customers=("Customer ID", "nunique")
    )
    .reset_index()
)

orders_customer_region["Orders per Customer"] = (
    orders_customer_region["Orders"] /
    orders_customer_region["Customers"].replace(0, pd.NA)
)

print("Orders per Customer by Region")
print(orders_customer_region)

# Orders per Customer by Month
orders_customer_month = (
    filtered_df.groupby("Month")
    .agg(
        Orders=("Order ID", "nunique"),
        Customers=("Customer ID", "nunique")
    )
    .reset_index()
)

orders_customer_month["Orders per Customer"] = (
    orders_customer_month["Orders"] /
    orders_customer_month["Customers"].replace(0, pd.NA)
)

print("Orders per Customer by Month")
print(orders_customer_month)
