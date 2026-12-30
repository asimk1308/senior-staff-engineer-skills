from pay import PaymentFailed, charge


def checkout(order, orders):
    try:
        payment_id = charge(order.id, order.total)
    except PaymentFailed:
        orders.mark(order.id, "unpaid")
        return "Payment failed. Please try again."
    orders.mark(order.id, "paid", payment_id=payment_id)
    return "Thank you for your order."
