"""One client for every service we call. Settings come from the platform."""
import requests

from . import breaker, settings


def call(method, url, **kwargs):
    send = lambda: requests.request(method, url, timeout=settings.http_client.timeout_ms / 1000, **kwargs)
    if settings.features.circuit_breaker == "on":
        send = breaker.wrap(url, send)
    response = send()
    response.raise_for_status()
    return response.json()
