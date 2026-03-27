def calculate_impact(risks, future_value):

    risk_penalty = len(risks) * 5000

    return {
        "risk_penalty": risk_penalty,
        "investment_loss": future_value,
        "total_loss": risk_penalty + future_value
    }