from invoices import total
from settings import for_partner

LINES = [{"price": 50, "count": 4}]


def test_partner_discount():
    assert total(LINES, for_partner(25)) == 150


def test_normal_discount():
    assert total(LINES) == 180
