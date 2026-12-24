import pandas as pd

sales_df = pd.read_excel("../data/train.xlsx")

sales_df["Year"] = sales_df["Order Date"].dt.year

sales_df["Month"] = sales_df["Order Date"].dt.month

sales_df["Quarter"] = sales_df["Order Date"].dt.quarter

from pathlib import Path

output_file = Path("../output/cleaned_data.xlsx")

sales_df.to_excel(output_file, index=False)

print("Saved to:", output_file.resolve())
