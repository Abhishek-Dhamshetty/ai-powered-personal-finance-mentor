def analyze_goals(goals, monthly_investment, rate=0.12):

    results = []

    r = rate / 12

    for goal in goals:
        name = goal["name"]
        amount = goal["amount"]
        years = goal["years"]

        months = years * 12

        future = monthly_investment * (((1 + r)**months - 1) / r)

        feasible = future >= amount

        results.append({
            "goal": name,
            "target": amount,
            "achievable": int(future),
            "status": "✅ Achievable" if feasible else "❌ Not Achievable"
        })

    return results