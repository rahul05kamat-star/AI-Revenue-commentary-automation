
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "output" / "cleaned_data.xlsx"

reporting_year = 2018

sales_df = pd.read_excel(DATA_FILE)

filtered_df = sales_df[sales_df["Year"] == reporting_year]

monthly_sales = (
    filtered_df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)
print("Monthly Sales:")
print(monthly_sales)

quarterly_sales = (
    filtered_df.groupby("Quarter")["Sales"]
    .sum()
    .reset_index()
)
print("Quarterly Sales:")
print(quarterly_sales)

yearly_sales = (
    filtered_df.groupby("Year")["Sales"]
    .sum()
    .reset_index()
)
print("Yearly Sales:")
print(yearly_sales)

regional_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)
print("Regional Sales:")
print(regional_sales)

customerwise_sales = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .reset_index()
)
print("Customer-wise Sales:")
print(customerwise_sales)
