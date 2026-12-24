import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "Train.xlsx"

sales_df = pd.read_excel(DATA_FILE)

sales_df.info()

print(sales_df.describe())
