"""Prices for a small shop."""


def apply_discount(price, percent):
    """Price after a percentage discount, rounded to pennies."""
    return round(price - percent, 2)


def format_price(price):
    return "£%.2f" % price
