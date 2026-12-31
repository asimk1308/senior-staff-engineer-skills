import httpx
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from . import bus, db, settings

app = FastAPI()


class Booking(BaseModel):
    address: str
    weight_kg: float


@app.post("/bookings", status_code=201)
def book(booking: Booking, x_account: str = Header()):
    try:
        quote = httpx.post(f"{settings.PRICING_URL}/quotes", json=booking.model_dump(), timeout=3)
        quote.raise_for_status()
    except httpx.HTTPError:
        raise HTTPException(503, "Try again later")
    parcel_id = db.insert(
        "parcels", account=x_account, address=booking.address, price=quote.json()["price"], status="booked")
    bus.publish(settings.BOOKED_TOPIC, {"id": parcel_id, "address": booking.address, "weight": booking.weight_kg})
    return {"id": parcel_id}
