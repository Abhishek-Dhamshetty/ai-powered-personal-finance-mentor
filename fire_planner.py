def calculate_fire_plan(age, income, expenses, savings):

    # Assumptions (simple but powerful)
    inflation = 0.06
    return_rate = 0.12
    retirement_age = 50

    years_left = retirement_age - age

    if years_left <= 0:
        return {"error": "Already at or past retirement age"}

    # Annual expenses
    annual_expense = expenses * 12

    # FIRE corpus (25x rule adjusted for inflation)
    future_expense = annual_expense * ((1 + inflation) ** years_left)
    fire_corpus = future_expense * 25

    # Monthly SIP required
    monthly_rate = return_rate / 12
    months = years_left * 12

    sip = (fire_corpus - savings * ((1 + return_rate) ** years_left)) / (
        ((1 + monthly_rate) ** months - 1) / monthly_rate
    )

    return {
        "years_left": years_left,
        "fire_corpus": int(fire_corpus),
        "monthly_sip": int(max(sip, 0))
    }