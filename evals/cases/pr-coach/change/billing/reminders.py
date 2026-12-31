def send_reminders(db, mailer):
    """Email everyone whose card expires this month. Runs every hour until all are sent."""
    customers = db.query(
        "SELECT id, email FROM customers WHERE card_expires_this_month AND NOT reminded")
    for customer in customers:
        mailer.send(customer.email, "card-expiring", customer_id=customer.id)
    db.execute("UPDATE customers SET reminded = true WHERE card_expires_this_month")
