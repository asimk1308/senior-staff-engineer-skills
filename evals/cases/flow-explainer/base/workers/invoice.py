from shared import bus, db


@bus.subscribe("order.placed")
def make_invoice(event):
    db.insert("invoices", order_id=event["id"], customer=event["customer"])
