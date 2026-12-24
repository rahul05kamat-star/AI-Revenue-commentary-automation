import pandas as pd

sales_df = pd.read_excel("../data/train.xlsx")

sales_df.info()

print(sales_df.describe())