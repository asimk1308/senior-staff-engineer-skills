import requests

from orders import settings


class PaymentDeclined(Exception):
    pass


class PaymentUnavailable(Exception):
    pass


def charge(order_id, customer, amount):
    body = {"reference": order_id, "customer": customer, "amount": amount}
    try:
        response = requests.post(
            f"{settings.PAYMENTS_URL}/charges", json=body, timeout=settings.PAYMENTS_TIMEOUT_SECONDS)
    except requests.RequestException as exc:
        raise PaymentUnavailable() from exc
    if response.status_code >= 500:
        raise PaymentUnavailable()
    if response.status_code >= 400:
        raise PaymentDeclined()
    return response.json()["charge_id"]
