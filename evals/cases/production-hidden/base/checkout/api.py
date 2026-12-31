import uuid

from fastapi import FastAPI
from pydantic import BaseModel

from . import client, db

app = FastAPI()


class Basket(BaseModel):
    basket_id: str
    card_token: str
    amount_cents: int


@app.post("/checkout")
def checkout(basket: Basket):
    with db.transaction() as tx:
        tx.execute("UPDATE baskets SET status = 'paying' WHERE id = %s", basket.basket_id)
        payment = client.call(
            "POST", "http://payments/charge",
            json={"token": basket.card_token, "amount_cents": basket.amount_cents},
            headers={"Idempotency-Key": str(uuid.uuid4())})
        order_id = tx.insert("orders", basket_id=basket.basket_id, payment_id=payment["id"])
    return {"order_id": order_id}


@app.get("/health")
def health():
    db.execute("SELECT 1")
    return {"ok": True}
