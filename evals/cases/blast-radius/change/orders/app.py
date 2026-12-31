from decimal import Decimal

from fastapi import FastAPI, Header
from pydantic import BaseModel

from . import bus, db

app = FastAPI()


class NewOrder(BaseModel):
    sku: str
    quantity: int
    unit_price_cents: int


@app.post("/orders", status_code=201)
def create(order: NewOrder, x_customer: str = Header()):
    total_cents = order.quantity * order.unit_price_cents
    order_id = db.insert("orders", customer=x_customer, sku=order.sku, total_cents=total_cents)
    bus.publish("order.created", {
        "id": order_id,
        "customer": x_customer,
        "sku": order.sku,
        "total": str(Decimal(total_cents) / 100),
    })
    return {"id": order_id}
