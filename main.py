import pandas as pd
import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

if api_key:
    print("API key loaded successfully.")
else:
    print("API key was not found")

first_etf_name = input("Enter first ETF file name: ")
second_etf_name = input("Enter second ETF file name: ")

first_file = first_etf_name + ".csv"
second_file = second_etf_name + ".csv"

try:
    data_1 = pd.read_csv(first_file)
    data_2 = pd.read_csv(second_file)

except FileNotFoundError:
    print("One of the ETF files was not found.")
    exit()

required_columns = {"ticker", "weight"}

if not required_columns.issubset(data_1.columns):
    print(f"{first_file} must contain ticker and weight columns.")
    exit()

if not required_columns.issubset(data_2.columns):
    print(f"{second_file} must contain ticker and weight columns.")
    exit()

etf_1 = dict(zip(data_1["ticker"], data_1["weight"]))
etf_2 = dict(zip(data_2["ticker"], data_2["weight"]))

print("\nETF Overlap Analyzer")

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


result = find_shared_holdings(etf_1, etf_2)

overlap_score = calculate_overlap_score(result)

print(f"\nComparing {first_etf_name} and {second_etf_name}")
print(f"\nOverlap score: {overlap_score:.1f}%")

sorted_holdings = sorted(
    result,
    key=lambda holding: holding["shared_weight"],
    reverse=True
)

for index, holding in enumerate(sorted_holdings, start=1):
    print(f"\n{index}. {holding['ticker']}")
    print(f"Shared weight: {holding['shared_weight']}%")
    print(f"ETF 1 weight: {holding['etf_1_weight']}%")
    print(f"ETF 2 weight: {holding['etf_2_weight']}%")
