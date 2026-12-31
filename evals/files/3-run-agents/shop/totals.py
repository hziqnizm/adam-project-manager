"""Totals for a basket. An item is a dict with name, price and quantity."""


def total(items):
    return round(sum(item["price"] * item["quantity"] for item in items), 2)


def item_count(items):
    return len(items)
