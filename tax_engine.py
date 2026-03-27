def calculate_tax(income, deductions):

    # OLD REGIME
    taxable_old = max(income - deductions, 0)

    if taxable_old <= 250000:
        tax_old = 0
    elif taxable_old <= 500000:
        tax_old = (taxable_old - 250000) * 0.05
    elif taxable_old <= 1000000:
        tax_old = 12500 + (taxable_old - 500000) * 0.2
    else:
        tax_old = 112500 + (taxable_old - 1000000) * 0.3

    # NEW REGIME (simplified)
    taxable_new = income

    if taxable_new <= 300000:
        tax_new = 0
    elif taxable_new <= 600000:
        tax_new = (taxable_new - 300000) * 0.05
    elif taxable_new <= 900000:
        tax_new = 15000 + (taxable_new - 600000) * 0.1
    elif taxable_new <= 1200000:
        tax_new = 45000 + (taxable_new - 900000) * 0.15
    else:
        tax_new = 90000 + (taxable_new - 1200000) * 0.2

    return {
        "old_tax": int(tax_old),
        "new_tax": int(tax_new),
        "best": "Old Regime" if tax_old < tax_new else "New Regime"
    }