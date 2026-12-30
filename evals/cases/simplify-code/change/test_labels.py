from labels import notify, page_size, stock_label


def test_labels():
    assert stock_label(2) == "Only 2 left"
    assert stock_label(9) == "In stock"


def test_page_size():
    assert page_size(None) == 20
    assert page_size(5) == 5


def test_notify():
    assert notify(["a"], lambda user: True) is True
