print("ETF Overlap Analyzer")

etf_1 = ["AAPL", "MSFT", "NVDA", "AMAZN", "TSLA"]
etf_2 = ["AAPL", "MSFT", "META", "GOOGL", "TSLA"]

def find_shared_holdings(first_etf, second_etf):
    overlapping_holdings = []
    
    for stock in first_etf:
        if stock in second_etf:                   #we use different names than the lists we have so that the user can put
            overlapping_holdings.append(stock)    # any etf names and the loop will run. first_etf will take the first etf name, in this case etf_1 but it can be any names. same for etf_2
                                            
    return overlapping_holdings

result = find_shared_holdings(etf_1, etf_2)
print(result)