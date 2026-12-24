import pandas as pd
from openpyxl import load_workbook
import os


# Load cleaned data
sales_df = pd.read_excel("../output/cleaned_data.xlsx")


# Convert Order Date to datetime
sales_df["Order Date"] = pd.to_datetime(sales_df["Order Date"])


# Get the date range
start_date = sales_df["Order Date"].min().replace(day=1)
end_date = sales_df["Order Date"].max().replace(day=1)


# Generate monthly periods
months = pd.date_range(
    start=start_date,
    end=end_date,
    freq="MS"
)


# Check the date range
print("Start date:", start_date)
print("End date:", end_date)
print("Number of months:", len(months))
print("First month:", months[0])
print("Last month:", months[-1])


# Load the cleaned data workbook
workbook = load_workbook("../output/cleaned_data.xlsx")


# Rename the source sheet
source_ws = workbook["Sheet1"]
source_ws.title = "Cleaned Data"


# Create Revenue FP&A sheet
model_ws = workbook.create_sheet("Revenue FP&A")


# Headers
model_ws["A1"] = "Month"
model_ws["B1"] = "Revenue"
model_ws["C1"] = "Prior Year Revenue"
model_ws["D1"] = "YoY Growth %"
model_ws["E1"] = "YTD Revenue"
model_ws["F1"] = "Previous Year YTD Revenue"


# Write the months into Excel
for row, month in enumerate(months, start=2):
    model_ws.cell(row=row, column=1, value=month)
    model_ws.cell(row=row, column=1).number_format = "mmm"


# Write Revenue formulas into Excel
for row in range(2, len(months) + 2):
    model_ws.cell(
        row=row,
        column=2,
        value=f'=SUMIFS(\'Cleaned Data\'!$R:$R,\'Cleaned Data\'!$S:$S,YEAR(A{row}),\'Cleaned Data\'!$T:$T,MONTH(A{row}))'
    )
model_ws.cell(row=row, column=2).number_format = "#,##0.00"

# Write Prior Year Revenue formulas into Excel
for row in range(2, len(months) + 2):

    if row < 14:
        # No prior-year data available for 2015
        model_ws.cell(row=row, column=3, value=None)

    else:
        model_ws.cell(
            row=row,
            column=3,
            value=f'=SUMIFS(\'Cleaned Data\'!$R:$R,\'Cleaned Data\'!$S:$S,YEAR(A{row})-1,\'Cleaned Data\'!$T:$T,MONTH(A{row}))'
        )
model_ws.cell(row=row, column=3).number_format = "#,##0.00"   

# Write YoY Growth formulas into Excel
for row in range(2, len(months) + 2):

    if row < 14:
        # No prior-year data available for 2015
        model_ws.cell(row=row, column=4, value=None)


    else:
        model_ws.cell(
            row=row,
            column=4,
            value=f'=IFERROR(B{row}/C{row}-1,"")'
        )
        model_ws.cell(row=row, column=4).number_format = "0.0%"

# Write YTD Revenue formulas into Excel
for row in range(2, len(months) + 2):

    if row == 2:
        model_ws.cell(
            row=row,
            column=5,
            value="=B2"
        )

    elif model_ws.cell(row=row, column=1).value.month == 1:
        model_ws.cell(
            row=row,
            column=5,
            value=f"=B{row}"
        )

    else:
        model_ws.cell(
            row=row,
            column=5,
            value=f"=E{row-1}+B{row}"
        )
model_ws.cell(row=row, column=5).number_format = "#,##0.00"

# Write Previous Year YTD Revenue formulas into Excel
for row in range(2, len(months) + 2):

    if row < 14:
        model_ws.cell(row=row, column=6, value=None)

    else:
        model_ws.cell(
            row=row,
            column=6,
            value=f'=SUMIFS(\'Cleaned Data\'!$R:$R,\'Cleaned Data\'!$S:$S,YEAR(A{row})-1,\'Cleaned Data\'!$T:$T,"<="&MONTH(A{row}))'
        )
model_ws.cell(row=row, column=6).number_format = "#,##0.00"      

# Check formulas written by Python
print("Revenue formula:", model_ws["B2"].value)
print("Prior Year formula:", model_ws["C14"].value)


# Save the workbook
output_file = "../output/revenue_fpa_model.xlsx"

workbook.save(output_file)

print(f"Workbook saved to: {output_file}")
