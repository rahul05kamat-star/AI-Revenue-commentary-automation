import pandas as pd

sales_df = pd.read_excel("../output/cleaned_data.xlsx")

reporting_year = 2018

filtered_df = sales_df[sales_df["Year"] == reporting_year]

monthly_sales = (
    filtered_df
    .groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

print(monthly_sales)

quarterly_sales = (
    filtered_df
    .groupby("Quarter")["Sales"]
    .sum()
    .reset_index()
)

print(quarterly_sales)

Yearly_sales = (
    filtered_df
    .groupby("Year")["Sales"]
    .sum()
    .reset_index()
)

print(Yearly_sales)

Regional_sales = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

print(Regional_sales)

Regional_sales = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

print(Regional_sales)

Customerwise_sales = (
    filtered_df
    .groupby("Customer Name")["Sales"]
    .sum()
    .reset_index()
)

print(Customerwise_sales)