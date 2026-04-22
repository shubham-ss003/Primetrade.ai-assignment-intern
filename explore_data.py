import pandas as pd

print("Loading Fear/Greed Index...")
fg_df = pd.read_excel('fear_greed_index.xlsx')
print(fg_df.info())
print(fg_df.head())

print("\nLoading Historical Data...")
hd_df = pd.read_excel('historical_data.xlsx')
print(hd_df.info())
print(hd_df.head())
