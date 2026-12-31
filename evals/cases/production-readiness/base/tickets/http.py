import time

import requests


def post(url, body, timeout=2):
    """Send a request to another service."""
    for attempt in range(4):
        try:
            response = requests.post(url, json=body, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            if attempt == 3:
                raise
            time.sleep(0.1)
