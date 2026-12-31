from . import audience, bus


@bus.subscribe("customer.updated")
def refresh(event):
    audience.upsert(event["id"], email=event["email"])
