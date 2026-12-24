import pandas as pd
from openpyxl import Workbook


# Load cleaned data
sales_df = pd.read_excel("../output/cleaned_data.xlsx")

# Convert Order Date to datetime
sales_df["Order Date"] = pd.to_datetime(sales_df["Order Date"])


# Create workbook
wb = Workbook()


# ============================================================
# CLEANED DATA SHEET
# ============================================================

data_ws = wb.active
data_ws.title = "Cleaned Data"

# Headers
data_ws.append(sales_df.columns.tolist())

# Data
for row in sales_df.itertuples(index=False):
    data_ws.append(row)


# ============================================================
# ANALYSIS SHEET
# ============================================================

analysis_ws = wb.create_sheet("Analysis")

# Headers
analysis_ws["A1"] = "Customer"
analysis_ws["B1"] = "Geography"
analysis_ws["C1"] = "Product Line"


# Create monthly headers: Jan-15 to Dec-18
months = pd.date_range(
    start="2015-01-01",
    end="2018-12-01",
    freq="MS"
)

for column, month in enumerate(months, start=4):
    cell = analysis_ws.cell(
        row=1,
        column=column,
       value=month.to_pydatetime()
    )

    cell.number_format = "mmm-yy"

ADD YEARLY HEADERS
# ============================================================

first_year_column = 52

years = [2015, 2016, 2017, 2018]

for column, year in enumerate(years, start=first_year_column):
    analysis_ws.cell(
        row=1,
        column=column,
        value=year
    )

# Create unique Customer + Geography + Product Line combinations
analysis_data = (
    sales_df[
        ["Customer Name", "Region", "Category"]
    ]
    .drop_duplicates()
    .sort_values(
        ["Customer Name", "Region", "Category"]
    )
    .reset_index(drop=True)
)


# Write combinations
for row_number, row in enumerate(
    analysis_data.itertuples(index=False),
    start=2
):

    analysis_ws.cell(
        row=row_number,
        column=1,
        value=row[0]
    )

    analysis_ws.cell(
        row=row_number,
        column=2,
        value=row[1]
    )

    analysis_ws.cell(
        row=row_number,
        column=3,
        value=row[2]
    )

first_data_row = 2
last_data_row = len(analysis_data) + 1

first_month_column = 4
last_month_column = 51

for row in range(first_data_row, last_data_row + 1):

    for column in range(first_month_column, last_month_column + 1):

        month_cell = analysis_ws.cell(
            row=1,
            column=column
        ).coordinate

        formula = (
            f'=SUMIFS('
            f"'Cleaned Data'!$R:$R,"
            f"'Cleaned Data'!$G:$G,$A{row},"
            f"'Cleaned Data'!$M:$M,$B{row},"
            f"'Cleaned Data'!$O:$O,$C{row},"
            f"'Cleaned Data'!$C:$C,\">=\"&{month_cell},"
            f"'Cleaned Data'!$C:$C,\"<\"&EDATE({month_cell},1)"
            f')'
        )

        analysis_ws.cell(
            row=row,
            column=column,
            value=formula
        )

total_row = last_data_row + 1

analysis_ws.cell(
    row=total_row,
    column=1,
    value="TOTAL"
)

# Total each month
for column in range(first_month_column, last_month_column + 1):

    column_letter = analysis_ws.cell(
        row=1,
        column=column
    ).column_letter

    analysis_ws.cell(
        row=total_row,
        column=column,
        value=f"=SUM({column_letter}{first_data_row}:{column_letter}{last_data_row})"
    )

# ============================================================
# SAVE WORKBOOK
# ============================================================

wb.save("../output/FP&A_Sales_Model.xlsx")

print("FP&A Sales Model created successfully!")