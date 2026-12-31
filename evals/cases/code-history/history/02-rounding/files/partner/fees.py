from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal

OLD_ROUNDING = True


def fee(weight_kg, rate):
    mode = ROUND_DOWN if OLD_ROUNDING else ROUND_HALF_UP
    return (Decimal(weight_kg) * Decimal(rate)).quantize(Decimal("0.01"), rounding=mode)
