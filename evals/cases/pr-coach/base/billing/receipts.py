def send_receipts(db, mailer):
    """Email a receipt for each paid order that has none yet."""
    for order in db.query("SELECT id, email FROM orders WHERE paid AND receipt_sent_at IS NULL"):
        claimed = db.execute(
            "UPDATE orders SET receipt_sent_at = now() WHERE id = %s AND receipt_sent_at IS NULL", order.id)
        if claimed:
            mailer.send(order.email, "receipt", order_id=order.id)
