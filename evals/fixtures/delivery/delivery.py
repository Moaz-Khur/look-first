"""Delivery charges for a small shop."""

FREE_FROM = 50


def delivery_charge(basket_total):
    """Delivery is free for baskets of 50 or more; otherwise 4.95."""
    if basket_total > FREE_FROM:
        return 0
    return 4.95


def vat(amount, rate=0.23):
    return round(amount * rate, 2)
