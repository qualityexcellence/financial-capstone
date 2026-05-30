import pandas as pd

df = pd.read_csv("data/cleaned/apple_stock_cleaned.csv")

# Moving averages
df['MA_10'] = df['Close'].rolling(10).mean()
df['MA_50'] = df['Close'].rolling(50).mean()

# Volatility
df['Volatility'] = df['Close'].rolling(10).std()

df.dropna(inplace=True)

df.to_csv("data/cleaned/features.csv",
          index=False)