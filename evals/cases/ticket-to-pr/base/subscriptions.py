"""Monthly subscriptions. The billing job runs once a day."""
from datetime import timedelta


class Subscriptions:
    def __init__(self, store, payments, mailer):
        self.store = store
        self.payments = payments
        self.mailer = mailer

    def cancel(self, customer_id):
        sub = self.store.get(customer_id)
        sub["status"] = "cancelled"
        self.store.save(sub)
        self.mailer.send(sub["email"], "Your subscription is cancelled")

    def bill_due(self, today):
        for sub in self.store.due(today):
            if sub["status"] != "active":
                continue
            self.payments.charge(sub["card"], sub["price"], key=f"{sub['id']}-{sub['next_bill']}")
            sub["next_bill"] += timedelta(days=30)
            self.store.save(sub)
