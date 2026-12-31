from . import bus, gateway


@bus.subscribe("order.created")
def charge(event):
    gateway.charge(
        customer=event["customer"],
        amount_cents=event["total_cents"],
        idempotency_key=f"order-{event['id']}",
    )
