def evaluate_risks(emergency_m, debt_r, has_insurance, income, expenses):

    risks = []

    if not has_insurance:
        risks.append({
            "type": "Insurance",
            "level": "HIGH",
            "reason": "No insurance",
            "impact": f"₹{income*6} risk exposure"
        })

    if emergency_m < 3:
        risks.append({
            "type": "Liquidity",
            "level": "HIGH",
            "reason": "Low emergency fund",
            "impact": f"₹{expenses*3} required buffer"
        })

    if debt_r > 0.4:
        risks.append({
            "type": "Debt",
            "level": "HIGH",
            "reason": "High EMI burden",
            "impact": "Interest draining income"
        })

    return risks