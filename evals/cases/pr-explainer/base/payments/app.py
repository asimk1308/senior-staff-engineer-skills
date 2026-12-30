from payments.gateway import CardRefused

MAX_CHARGE = 1000


def post_charge(body, gateway, ledger):
    previous = ledger.find(body["reference"])
    if previous:
        return 200, {"result": "duplicate", "charge_id": previous.id}
    if body["amount"] > MAX_CHARGE:
        return 422, {"result": "limit_exceeded"}
    try:
        receipt = gateway.charge(body["customer"], body["amount"])
    except CardRefused:
        return 402, {"result": "declined"}
    charge = ledger.record(body["reference"], receipt)
    return 201, {"result": "approved", "charge_id": charge.id}
