from . import bus, db


@bus.subscribe("customer.updated")
def copy_customer(event):
    """Invoices must show the customer's full legal name."""
    db.execute("UPDATE billing_customers SET legal_name = %s WHERE id = %s", event["name"], event["id"])
