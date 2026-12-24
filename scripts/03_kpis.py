import pandas as pd

sales_df = pd.read_excel("../output/cleaned_data.xlsx")

reporting_year = 2018

filtered_df = sales_df[sales_df["Year"] == reporting_year]

print(filtered_df.head())

print(filtered_df.shape)

total_sales = filtered_df["Sales"].sum()

total_orders = filtered_df["Order ID"].nunique()

total_customers = filtered_df["Customer ID"].nunique()

average_order_value = total_sales / total_orders

average_sales_per_customer = total_sales / total_customers

print("Reporting Year:", reporting_year)
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Order Value:", average_order_value)
print("Average Sales per Customer:", average_sales_per_customer)
