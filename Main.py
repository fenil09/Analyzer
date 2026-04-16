import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


tickers = ["NVDA","JPM","CVX","JNJ","GLD"]

data = yf.download(tickers=tickers,period="2y")['Close']

returns = data.pct_change().dropna()

print(returns.head(10))
print("\n=== Average Daily Return Per Stock")
print(returns.mean().round(4))

# we are the getting the highest average for the daily returns between the stocks
Average = returns.mean().round(4)
max_Average = Average.max()
print("Stock growing most on Average",max_Average)

# Getting the most wildest stock is the one having the highest standard deviation
print("wildest stock",(returns.std().round(4)))


# Calculating Rolling volatility to see the risks or how the stocks were moving 

rolling_Vol = returns.rolling(window=20).std() * np.sqrt(252)
print(rolling_Vol.tail(10).mean().round(4))
# Upon getting the rolling volatality we got to know that NVDA is the most
# risky stock option.

# Lets get the current rolling volatility to understand how the stock options are behaving
print("\n === Most recent volatility")
print(rolling_Vol.iloc[-1].round(4))

# from the data obtained we got to know that NVDA is the most risket yet GLD is second most riskest option moving forward
