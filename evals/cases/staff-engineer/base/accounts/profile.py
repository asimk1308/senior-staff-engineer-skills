from . import bus, db


def update_profile(customer_id, name, email):
    db.execute("UPDATE customers SET name = %s, email = %s WHERE id = %s", name, email, customer_id)
    bus.publish("customer.updated", {"id": customer_id, "name": name, "email": email})
