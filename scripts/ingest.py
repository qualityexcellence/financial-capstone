import yfinance as yf
import pandas as pd

ticker = "AAPL"

data = yf.download(ticker,
                   start="2020-01-01",
                   end="2025-01-01")

data.to_csv("data/raw/apple_stock.csv")

print(data.head())