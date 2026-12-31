import time
import requests

BASE = "https://partner.example/v1"


def save_address(customer, address):
    requests.put(f"{BASE}/customers/{customer}/address", json=address, timeout=5).raise_for_status()


def confirmation(customer):
    time.sleep(2)
    return requests.get(f"{BASE}/customers/{customer}/confirmation", timeout=5).json()
