"""Monthly invoices."""
from settings import load_settings


def total(lines, settings=None):
    settings = settings or load_settings()
    amount = sum(line["price"] * line["count"] for line in lines)
    if settings["discount_from"] <= amount:
        amount -= amount * settings["discount_percent"] / 100
    return round(amount, 2)
