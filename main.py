import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

if api_key:
    print("API key loaded successfully.")
else:
    print("API key was not found")
    exit()

print("\nETF Overlap Analyzer")

def get_etf_holdings(etf_symbol):

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "ETF_PROFILE",
        "symbol": etf_symbol,
        "apikey": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "holdings" not in data:
        print(data)
        return {}

    holdings = data["holdings"]
    etf_holdings = {}

    for holding in holdings:
        symbol = holding["symbol"]
        weight = round(float(holding["weight"]) * 100, 2)
        etf_holdings[symbol] = weight

    return etf_holdings

def find_shared_holdings(first_etf, second_etf):
    overlapping_holdings = []
    
    for stock in first_etf:
        if stock in second_etf:                   
            overlapping_holdings.append({
                "ticker": stock,
                "etf_1_weight": first_etf[stock],
                "etf_2_weight": second_etf[stock]
            })                                         
                                            

    return overlapping_holdings

def calculate_overlap_score(shared_holdings):
    overlap_score = 0

    for holding in shared_holdings:
        

        shared_weight = min(
            holding["etf_1_weight"],
            holding["etf_2_weight"]
        )

        holding["shared_weight"] = shared_weight

        overlap_score += shared_weight
    
    return overlap_score

first_etf_symbol = input("Enter the first ETF ticker: ").upper()
second_etf_symbol = input("Enter the second ETF ticker: ").upper()

etf_1 = get_etf_holdings(first_etf_symbol)

time.sleep(1.2)

etf_2 = get_etf_holdings(second_etf_symbol)

if not etf_1 or not etf_2:
    print("Could not load one or both ETFs.")
    exit()

shared_holdings = find_shared_holdings(etf_1, etf_2)
overlap_score = calculate_overlap_score(shared_holdings)

print(f"\nComparing {first_etf_symbol} and {second_etf_symbol}")
print(f"\nOverlap score: {overlap_score:.1f}%")

sorted_holdings = sorted(
    shared_holdings,
    key=lambda holding: holding["shared_weight"],
    reverse=True
)[:10]

for index, holding in enumerate(sorted_holdings, start=1):
    print(f"\n{index}. {holding['ticker']}")
    print(f"Shared weight: {holding['shared_weight']}%")
    print(f"ETF 1 weight: {holding['etf_1_weight']}%")
    print(f"ETF 2 weight: {holding['etf_2_weight']}%")
