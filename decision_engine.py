def decision_engine(emergency_m, debt_r, has_insurance):

    reasons = []

    if not has_insurance:
        reasons.append("No insurance")

    if emergency_m < 3:
        reasons.append("Low emergency fund")

    if debt_r > 0.4:
        reasons.append("High debt")

    if reasons:
        return "❌ NOT RECOMMENDED", reasons

    return "✅ SAFE", []