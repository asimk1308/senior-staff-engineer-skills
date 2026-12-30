import requests

URL = "https://pay.example.com/charges"


class PaymentFailed(Exception):
    pass


def charge(order_id, amount):
    """Charge the customer and return the payment id."""
    try:
        answer = requests.post(URL, json={"amount": str(amount)}, headers={"Idempotency-Key": f"order-{order_id}"}, timeout=5)
    except requests.Timeout as exc:
        raise PaymentFailed("timeout") from exc
    if answer.status_code != 200:
        raise PaymentFailed(answer.text)
    return answer.json()["id"]
