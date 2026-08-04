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

def generate_insights(
    first_etf_symbol,
    second_etf_symbol,
    overlap_score,
    sorted_holdings,
    sorted_sectors
):
    insights = []

    if overlap_score >= 50:
        insights.append(
            f"{first_etf_symbol} and {second_etf_symbol} have a high "
            f"weighted overlap of {overlap_score:.1f}%."
        )
    elif overlap_score >= 25:
        insights.append(
            f"{first_etf_symbol} and {second_etf_symbol} have a moderate "
            f"weighted overlap of {overlap_score:.1f}%."
        )
    else:
        insights.append(
            f"{first_etf_symbol} and {second_etf_symbol} have a low "
            f"weighted overlap of {overlap_score:.1f}%."
        )
    top_tickers = []

    for holding in sorted_holdings[:3]:
        top_tickers.append(holding["ticker"])
    
    top_tickers_text = ", ".join(top_tickers)

    insights.append(
        f"The overlap is mainly driven by {top_tickers_text}."
    )

    largest_sector_difference = sorted_sectors[0]

    if (
        largest_sector_difference["etf_1_weight"]
        > largest_sector_difference["etf_2_weight"]
    ):
        higher_sector_etf = first_etf_symbol
    else:
        higher_sector_etf = second_etf_symbol
    
    insights.append(
        f"{higher_sector_etf} has more exposure to "
        f"{largest_sector_difference['sector']}, with a "
        f"{largest_sector_difference['difference']:.1f}% difference."
    )

    if overlap_score >= 50:
        insights.append(
            "These ETFs may provide limited diversification because "
            "a large portion of their weighted holdings overlap."
        )


    
    return insights
    