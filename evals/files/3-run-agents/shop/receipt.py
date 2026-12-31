"""The printed receipt."""

from shop.text import format_price
from shop.totals import total


def receipt(items):
    lines = [f"{item['quantity']} x {item['name']}" for item in items]
    return "\n".join(lines + [f"Total: {format_price(total(items))}"])
