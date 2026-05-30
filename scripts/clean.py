import pandas as pd

df = pd.read_csv("data/raw/apple_stock.csv")

# Remove missing values
df.dropna(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

df.to_csv("data/cleaned/apple_stock_cleaned.csv",
          index=False)

print("Data cleaned successfully")