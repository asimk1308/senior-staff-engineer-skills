def place_order(request, store):
    order = store.create(customer=request["customer"], total=request["total"], status="placed")
    return 201, {"order_id": order.id, "status": order.status}
