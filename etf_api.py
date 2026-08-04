import requests

def get_etf_holdings(etf_symbol, api_key):

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "ETF_PROFILE",
        "symbol": etf_symbol,
        "apikey": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()
    

    if "holdings" not in data or "sectors" not in data:
        print("ETF data could not be found.")
        return {}, {}

    holdings = data["holdings"]
    sectors = data["sectors"]

    etf_holdings = {}
    etf_sectors = {}

    for holding in holdings:
        symbol = holding["symbol"]
        weight = round(float(holding["weight"]) * 100, 2)
        etf_holdings[symbol] = weight

    
 
    for sector in sectors:
        sector_name = sector["sector"]
        sector_weight = round(float(sector["weight"]) * 100, 2)

        etf_sectors[sector_name] = sector_weight
    
    return etf_holdings, etf_sectors