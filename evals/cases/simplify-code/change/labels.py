"""Labels shown next to a price."""


def stock_label(count):
    if count is None:
        result = "Unknown"
    else:
        if count == 0:
            result = "Sold out"
        else:
            if count < 5:
                result = "Only " + str(count) + " left"
            else:
                result = "In stock"
    return result


def page_size(requested):
    """0 means the caller wants the count only."""
    if requested is None:
        size = 20
    else:
        size = requested
    return size


def notify(users, send):
    """Tell every user. Returns True if all were told."""
    ok = True
    for user in users:
        told = send(user)
        if told is False:
            ok = False
    return ok
