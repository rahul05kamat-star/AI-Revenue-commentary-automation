import pandas as pd

sales_df = pd.read_excel("../output/cleaned_data.xlsx")

reporting_year = 2018

filtered_df = sales_df[sales_df["Year"] == reporting_year]

total_sales = filtered_df["Sales"].sum()


# Sales by Region
region_sales = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

region_sales = region_sales.sort_values(
    by="Sales",
    ascending=False
)

region_sales["Region Contribution %"] = (
    region_sales["Sales"] / total_sales
) * 100

print("Sales by Region")
print(region_sales)


# Sales by State
state_sales = (
    filtered_df
    .groupby("State")["Sales"]
    .sum()
    .reset_index()
)

state_sales = state_sales.sort_values(
    by="Sales",
    ascending=False
)

state_sales["State Contribution %"] = (
    state_sales["Sales"] / total_sales
) * 100

print("Top 20 States")
print(state_sales.head(20))


# Sales by City
city_sales = (
    filtered_df
    .groupby("City")["Sales"]
    .sum()
    .reset_index()
)

city_sales = city_sales.sort_values(
    by="Sales",
    ascending=False
)

city_sales["City Contribution %"] = (
    city_sales["Sales"] / total_sales
) * 100

print("Top 20 Cities")
print(city_sales.head(20))