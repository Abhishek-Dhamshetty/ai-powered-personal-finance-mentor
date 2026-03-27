def simulate_growth(monthly, years=10, rate=0.12):

    months = years * 12
    r = rate / 12

    return int(monthly * (((1 + r)**months - 1) / r))