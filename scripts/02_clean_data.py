
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "Train.xlsx"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sales_df = pd.read_excel(DATA_FILE)

sales_df["Order Date"] = pd.to_datetime(sales_df["Order Date"])

sales_df["Year"] = sales_df["Order Date"].dt.year
sales_df["Month"] = sales_df["Order Date"].dt.month
sales_df["Quarter"] = sales_df["Order Date"].dt.quarter

output_file = OUTPUT_DIR / "cleaned_data.xlsx"

sales_df.to_excel(output_file, index=False)

print("Saved to:", output_file)
