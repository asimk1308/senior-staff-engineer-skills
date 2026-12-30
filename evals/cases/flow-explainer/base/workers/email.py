import logging

from shared import bus, mailer

log = logging.getLogger(__name__)


@bus.subscribe("order.created")
def send_confirmation(event):
    try:
        mailer.send(event["customer"], template="order-confirmation", order=event["id"])
    except mailer.MailError:
        log.warning("mail failed for order %s", event["id"])
