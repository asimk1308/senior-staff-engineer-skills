from decimal import Decimal

from fastapi import FastAPI, Header
from pydantic import BaseModel

from . import bus, db

app = FastAPI()
LIMIT = Decimal("500")


class NewOrder(BaseModel):
    sku: str
    total: Decimal


@app.post("/orders", status_code=201)
def create(order: NewOrder, x_customer: str = Header()):
    status = "on_hold" if order.total > LIMIT else "accepted"
    order_id = db.insert("orders", customer=x_customer, sku=order.sku, total=order.total, status=status)
    if status == "accepted":
        bus.publish("order.created", {"id": order_id, "customer": x_customer})
    return {"id": order_id, "status": status}


@app.post("/orders/{order_id}/release")
def release(order_id: int):
    db.update("orders", order_id, status="accepted")
    return {"id": order_id, "status": "accepted"}
