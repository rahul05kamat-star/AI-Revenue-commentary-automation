import pandas as pd

sales_df = pd.read_excel("../output/cleaned_data.xlsx")

reporting_year = 2018

filtered_df = sales_df[sales_df["Year"] == reporting_year]

total_sales = filtered_df["Sales"].sum()

# Product Sales
product_sales = (
    filtered_df
    .groupby("Product Name")["Sales"]
    .sum()
    .reset_index()
)

product_sales = product_sales.sort_values(
    by="Sales",
    ascending=False
)

product_sales["Product Mix %"] = (
    product_sales["Sales"] / total_sales
) * 100

top20_products = product_sales.head(20)
bottom20_products = product_sales.tail(20)

# Category Sales
category_sales = (
    filtered_df
    .groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

category_sales = category_sales.sort_values(
    by="Sales",
    ascending=False
)

category_sales["Category Contribution %"] = (
    category_sales["Sales"] / total_sales
) * 100

# Sub-Category Sales
subcategory_sales = (
    filtered_df
    .groupby("Sub-Category")["Sales"]
    .sum()
    .reset_index()
)

subcategory_sales = subcategory_sales.sort_values(
    by="Sales",
    ascending=False
)

print(top20_products)
print(bottom20_products)
print(category_sales)
print(subcategory_sales)