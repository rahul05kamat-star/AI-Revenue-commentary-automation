
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "output" / "cleaned_data.xlsx"

reporting_year = 2018

sales_df = pd.read_excel(DATA_FILE)
filtered_df = sales_df[sales_df["Year"] == reporting_year]

customer_sales = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values(by="Sales", ascending=False)
)

top20_customers = customer_sales.head(20)
bottom20_customers = customer_sales.tail(20)

total_sales = filtered_df["Sales"].sum()

customer_sales["Contribution %"] = (
    customer_sales["Sales"] / total_sales
) * 100

customer_sales["Cumulative %"] = (
    customer_sales["Contribution %"].cumsum()
)

customer_sales["Pareto"] = (
    customer_sales["Cumulative %"].shift(fill_value=0) < 80
)

print("Top 20 Customers:")
print(top20_customers)

print("Bottom 20 Customers:")
print(bottom20_customers)

print("Customer Pareto Analysis:")
print(customer_sales.head(20))
