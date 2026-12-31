"""Everything that talks to the delivery partner."""

import time
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal

import requests

BASE = "https://partner.example/v1"
OLD_ROUNDING = True


def save_address(customer, address):
    response = requests.put(f"{BASE}/customers/{customer}/address", json=address, timeout=5)
    response.raise_for_status()


def confirmation(customer):
    time.sleep(2)
    response = requests.get(f"{BASE}/customers/{customer}/confirmation", timeout=5)
    return response.json()


def fee(weight_kg, rate):
    mode = ROUND_DOWN if OLD_ROUNDING else ROUND_HALF_UP
    return (Decimal(weight_kg) * Decimal(rate)).quantize(Decimal("0.01"), rounding=mode)
