def analyze_portfolio(investments):

    total = sum(investments.values())

    if total == 0:
        return {"error": "No investments"}

    allocation = {}
    for k, v in investments.items():
        allocation[k] = round((v / total) * 100, 2)

    # Simple diversification score
    unique_assets = len(investments)

    if unique_assets >= 4:
        score = "Good Diversification"
    elif unique_assets >= 2:
        score = "Moderate"
    else:
        score = "Poor"

    return {
        "total": total,
        "allocation": allocation,
        "diversification": score
    }