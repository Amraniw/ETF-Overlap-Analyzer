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