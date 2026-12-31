from . import db


def monthly_points(customer):
    """One point for each full 10.00 spent in the loyalty shop."""
    total_cents = db.scalar(
        "SELECT COALESCE(SUM(price_cents), 0) FROM loyalty_purchases WHERE customer = %s", customer)
    return total_cents // 1000
