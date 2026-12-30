class CardRefused(Exception):
    pass


class Gateway:
    def __init__(self, provider):
        self.provider = provider

    def charge(self, customer, amount):
        answer = self.provider.charge(customer=customer, amount=amount)
        if not answer["ok"]:
            raise CardRefused()
        return answer["receipt"]
