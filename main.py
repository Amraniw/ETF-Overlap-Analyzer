import os
import time
from dotenv import load_dotenv
from etf_api import get_etf_holdings

from analysis import (
    find_shared_holdings,
    calculate_overlap_score,
    compare_sectors,
    generate_insights
)

def main():

    load_dotenv()
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")

    if api_key:
        print("API key loaded successfully.")
    else:
        print("API key was not found")
        return
    
    print("\nETF Overlap Analyzer")
    
    first_etf_symbol = input("Enter the first ETF ticker: ").upper()
    second_etf_symbol = input("Enter the second ETF ticker: ").upper()

    etf_1, sectors_1 = get_etf_holdings(first_etf_symbol, api_key)

    time.sleep(1.2)

    etf_2, sectors_2 = get_etf_holdings(second_etf_symbol, api_key)

    if not etf_1 or not etf_2 or not sectors_1 or not sectors_2:
        print("Could not load one or both ETFs.")
        return

    shared_holdings = find_shared_holdings(etf_1, etf_2)
    overlap_score = calculate_overlap_score(shared_holdings)
    sector_comparison = compare_sectors(sectors_1, sectors_2)

    sorted_sectors = sorted(
         sector_comparison,
         key=lambda sector: sector["difference"],
         reverse=True
         )

    print("\n" + "=" *50)
    print(f"{first_etf_symbol} vs {second_etf_symbol} ETF ANALYSIS")
    print("=" * 50)

    print(f"\nWeighted overlap score: {overlap_score:.1f}%")
    print(f"Number of shared holdings: {len(shared_holdings)}")

    print("\nTOP 10 SHARED HOLDINGS")
    print("-" * 50)


    sorted_holdings = sorted(
        shared_holdings,
        key=lambda holding: holding["shared_weight"],
        reverse=True
        )[:10]
    
    insights = generate_insights (
    first_etf_symbol,
    second_etf_symbol,
    overlap_score,
    sorted_holdings,
    sorted_sectors
    )


    for index, holding in enumerate(sorted_holdings, start=1):
        print(f"\n{index}. {holding['ticker']}")
        print(f"Shared weight: {holding['shared_weight']}%")
        print(f"ETF 1 weight: {holding['etf_1_weight']}%")
        print(f"ETF 2 weight: {holding['etf_2_weight']}%")

    print("\nSECTOR DIFFERENCES")
    print("-" * 50)

    for index, sector in enumerate(sorted_sectors, start=1):
        print(f"\n{index}. {sector['sector']}")
        print(f"{first_etf_symbol} weight: {sector ['etf_1_weight']}%")
        print(f"{second_etf_symbol} weight: {sector ['etf_2_weight']}%")
        print(f"Difference: {sector['difference']:.1f}%")
    
    print("\nANALYSIS INSIGHTS")
    print("-" * 50)

    for insight in insights:
        print(f"-{insight}")

if __name__ == "__main__":
    main()

