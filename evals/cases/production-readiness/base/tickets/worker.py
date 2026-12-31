import logging

import requests

from . import bus, db, http, mail

log = logging.getLogger(__name__)
SEATS = "http://seats/reserve"
VENUES = "http://venues"


@bus.subscribe("payment.completed")
def issue(payment):
    seats = reserve(payment)
    venue = requests.get(f"{VENUES}/{payment['venue']}").json()
    for seat in seats:
        db.execute(
            "INSERT INTO tickets (payment_id, seat, venue) VALUES (%s, %s, %s)",
            payment["id"], seat, venue["name"])
    mail.send_tickets(payment["email"], seats, venue)


def reserve(payment):
    for attempt in range(3):
        try:
            return http.post(SEATS, {"count": payment["count"]})["seats"]
        except requests.RequestException:
            log.warning("seats failed, attempt %s", attempt + 1)
    raise RuntimeError("could not reserve seats")
