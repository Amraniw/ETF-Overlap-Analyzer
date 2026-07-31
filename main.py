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

def compare_sectors(first_sectors, second_sectors):
    sector_comparison = []

    for sector in first_sectors:
        if sector in second_sectors:
            weight_difference = abs(
                first_sectors[sector] - second_sectors[sector]
            )
            sector_comparison.append({
                "sector": sector,
                "etf_1_weight": first_sectors[sector],
                "etf_2_weight": second_sectors[sector],
                "difference": weight_difference
            })
    return sector_comparison


first_etf_symbol = input("Enter the first ETF ticker: ").upper()
second_etf_symbol = input("Enter the second ETF ticker: ").upper()

etf_1, sectors_1 = get_etf_holdings(first_etf_symbol)

time.sleep(1.2)

etf_2, sectors_2 = get_etf_holdings(second_etf_symbol)

if not etf_1 or not etf_2 or not sectors_1 or not sectors_2:
    print("Could not load one or both ETFs.")
    exit()


shared_holdings = find_shared_holdings(etf_1, etf_2)
overlap_score = calculate_overlap_score(shared_holdings)
sector_comparison = compare_sectors(sectors_1, sectors_2)

sorted_sectors = sorted(
    sector_comparison,
    key=lambda sector: sector["difference"],
    reverse=True
)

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

print("\nSector comparison:")

for index, sector in enumerate(sorted_sectors, start=1):
    print(f"\n{index}. {sector['sector']}")
    print(f"{first_etf_symbol} weight: {sector ['etf_1_weight']}%")
    print(f"{second_etf_symbol} weight: {sector ['etf_2_weight']}%")
    print(f"Difference: {sector['difference']:.1f}%")

