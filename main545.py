stocks = {"AAPL": 612.78,"FB": 10.75,"MSFT": 305.20,"GOOG": 120.50}
 
min_ticker = min(stocks, key=stocks.get)
min_price = stocks[min_ticker]

max_ticker = max(stocks, key=stocks.get)
max_price = stocks[max_ticker]

print(f"{min_price} {min_ticker}")
print(f"{max_price} {max_ticker}")