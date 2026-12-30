import requests

URL = "https://pay.example.com/charges"
ATTEMPTS = 3


class PaymentFailed(Exception):
    pass


def charge(order_id, amount):
    """Charge the customer and return the payment id."""
    for _ in range(ATTEMPTS):
        try:
            answer = requests.post(URL, json={"amount": str(amount)}, headers={"Idempotency-Key": f"order-{order_id}"}, timeout=2)
        except requests.Timeout:
            continue
        if answer.status_code != 200:
            raise PaymentFailed(answer.text)
        return answer.json()["id"]
    return None
