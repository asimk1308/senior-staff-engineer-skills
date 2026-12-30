from orders.payment_client import PaymentDeclined, PaymentUnavailable, charge


def place_order(request, store):
    order = store.create(customer=request["customer"], total=request["total"], status="pending")
    try:
        charge_id = charge(order.id, order.customer, order.total)
    except PaymentDeclined:
        store.update(order.id, status="payment_failed")
        return 402, {"order_id": order.id, "message": "Your card was declined."}
    except PaymentUnavailable:
        return 202, {"order_id": order.id, "status": "pending"}
    store.update(order.id, status="paid", charge_id=charge_id)
    return 201, {"order_id": order.id, "status": "paid"}
