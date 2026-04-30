def calculate_units(balance, risk_percent, atr):
    risk_amount = balance * risk_percent

    if atr == 0:
        return 0

    units = risk_amount / atr
    return int(units)