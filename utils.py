def savings_ratio(income, expenses):
    return (income - expenses) / income


def debt_ratio(emi, income):
    return emi / income


def emergency_fund(savings, expenses):
    return savings / expenses


def calculate_score(savings_r, debt_r, emergency_m):

    score = 0

    score += 30 if savings_r > 0.2 else 20 if savings_r > 0.1 else 10
    score += 30 if debt_r < 0.2 else 20 if debt_r < 0.4 else 10
    score += 40 if emergency_m > 6 else 25 if emergency_m > 3 else 10

    return score