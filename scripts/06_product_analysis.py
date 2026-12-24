
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "output" / "cleaned_data.xlsx"

reporting_year = 2018

sales_df = pd.read_excel(DATA_FILE)
filtered_df = sales_df[sales_df["Year"] == reporting_year]

total_sales = filtered_df["Sales"].sum()

# Product Sales
product_sales = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
)

product_sales["Product Mix %"] = (
    product_sales["Sales"] / total_sales * 100
    if total_sales != 0 else 0
)

top20_products = product_sales.head(20)
bottom20_products = product_sales.tail(20)

# Category Sales
category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
)

category_sales["Category Contribution %"] = (
    category_sales["Sales"] / total_sales * 100
    if total_sales != 0 else 0
)

# Sub-Category Sales
subcategory_sales = (
    filtered_df.groupby("Sub-Category")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
)

print("Top 20 Products:")
print(top20_products)

print("Bottom 20 Products:")
print(bottom20_products)

print("Category Sales:")
print(category_sales)

print("Sub-Category Sales:")
print(subcategory_sales)
