print("ETF Overlap Analyzer")

etf_1 = {
    "AAPL": 7.2,
    "MSFT": 6.4,
    "NVDA": 5.8,
    "AMZN": 3.5,
    "TSLA": 2.1
}

etf_2 = {
    "AAPL": 8.5,
    "MSFT": 7.9,
    "META": 5.4,
    "GOOGL": 4.8,
    "TSLA": 3.0
}

def find_shared_holdings(first_etf, second_etf):
    overlapping_holdings = []
    
    for stock in first_etf:
        if stock in second_etf:                   #we use different names than the lists we have so that the user can put
            overlapping_holdings.append({
                "ticker": stock,
                "etf_1_weight": first_etf[stock],
                "etf_2_weight": second_etf[stock]
            })                                         # any etf names and the loop will run. first_etf will take the first etf name, in this case etf_1 but it can be any names. same for etf_2
                                            
    return overlapping_holdings

result = find_shared_holdings(etf_1, etf_2)

for holding in result:
    print(f"\n{holding['ticker']}")
    print(f"ETF 1 weight: {holding['etf_1_weight']}%")
    print(f"ETF 2 weight: {holding['etf_2_weight']}%")
