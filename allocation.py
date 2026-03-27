def optimal_allocation(surplus, debt_r, emergency_m):

    if emergency_m < 3:
        return {
            "Emergency": surplus * 0.4,
            "Debt": surplus * 0.3,
            "Investment": surplus * 0.2,
            "Insurance": surplus * 0.1
        }
    else:
        return {
            "Emergency": surplus * 0.2,
            "Debt": surplus * 0.2,
            "Investment": surplus * 0.5,
            "Insurance": surplus * 0.1
        }