print("ETF Overlap Analyzer")

etf_1 = ["AAPL", "MSFT", "NVDA", "AMAZN"]
etf_2 = ["AAPL", "MSFT", "META", "GOOGL"]

overlapping_holdings = []

for stock in etf_1:
    if stock in etf_2:
        overlapping_holdings.append(stock)
    
print(overlapping_holdings)