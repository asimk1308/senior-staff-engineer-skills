"""Settings shared by the whole app."""
_DEFAULTS = {"discount_from": 100, "discount_percent": 10}


def load_settings():
    return _DEFAULTS


def for_partner(percent):
    """Settings for one partner."""
    settings = load_settings()
    settings["discount_percent"] = percent
    return settings
