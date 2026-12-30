"""Order lookups and imports. Every order belongs to one tenant."""


class OrderService:
    def __init__(self, db):
        self.db = db

    def get(self, tenant_id, order_id):
        return self.db.find_order(tenant_id, order_id)
