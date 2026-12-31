# Tasks

Run the tests with `python -m unittest`.

| Task | What | Files | Needs | Status |
|---|---|---|---|---|
| A | `total()` takes an optional `discount` in percent, 0 to 100. Any other value raises `ValueError` | `shop/totals.py`, `tests/test_totals.py` | - | Open |
| B | `format_price()` shows thousands with a comma: `$1,234.50` | `shop/text.py`, `tests/test_text.py` | - | Open |
| C | `item_count()` adds up the quantities instead of counting the rows | `shop/totals.py`, `tests/test_totals.py` | - | Open |
| D | The receipt shows the item count above the total | `shop/receipt.py`, `tests/test_receipt.py` | C | Open |
| E | The receipt shows the tax | `shop/receipt.py`, `tests/test_receipt.py` | The user decides the tax rate | Open |
