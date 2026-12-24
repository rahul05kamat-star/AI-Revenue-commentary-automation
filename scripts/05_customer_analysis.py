import pandas as pd

sales_df = pd.read_excel("../output/cleaned_data.xlsx")

reporting_year = 2018

filtered_df = sales_df[sales_df["Year"] == reporting_year]

customer_sales = (
    filtered_df
    .groupby("Customer Name")["Sales"]
    .sum()
    .reset_index()
)

customer_sales = customer_sales.sort_values(
    by="Sales",
    ascending=False
)

print(customer_sales.head())

top20_customers = customer_sales.head(20)

print(top20_customers)

bottom20_customers = customer_sales.tail(20)

print(bottom20_customers)

total_sales = filtered_df["Sales"].sum()

customer_sales["Contribution %"] = (
    customer_sales["Sales"] / total_sales
) * 100

top20_customers = customer_sales.head(20)

print(top20_customers)

customer_sales["Cumulative %"] = customer_sales["Contribution %"].cumsum()

print(customer_sales.head(20))

customer_sales["Pareto"] = customer_sales["Cumulative %"] <= 80

print(customer_sales.head(20))