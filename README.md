# overlap-demo

A tiny shop backend used to demo [Overlap](https://github.com/cse3300-fall-2026/cse3300fall2026-creative-project-drew-bomar).
Point two or more coding agents at overlapping tasks (e.g. both touching `shop/billing.py`)
and watch Overlap flag the conflict.

Run tests: `python3 -m unittest`

## Setup on a new machine

```bash
git clone https://github.com/drew-bomar/overlap-demo.git   # HTTPS: no SSH key needed
cd overlap-demo
```

Then run the install command from Overlap's Settings page (Generate token → copy the command) inside this folder.

## Demo prompts

Each pair is run at the same time: **Developer 1** on one machine, **Developer 2** on the other. In Claude Code, say:

> Follow demo prompt 1A in the README.

### Pair 1: same function (expect a high-severity flag)

**1A (Developer 1):** Create a branch named `shipping-fee`. In `shop/billing.py`, change `calculate_total` to add a flat $5.99 shipping fee (599 cents) to orders whose subtotal is under $50, applied after discounts and before tax. Add tests for it in `tests/test_shop.py` and run the tests.

**1B (Developer 2):** Create a branch named `state-tax`. In `shop/billing.py`, change `calculate_total` to take an optional `state` argument and use a per-state tax rate (CA 7.25%, NY 4%, TX 6.25%, anything else 8%) instead of the fixed `TAX_RATE`. Add tests for it in `tests/test_shop.py` and run the tests.

### Pair 2: same file, different methods (expect a medium-severity flag)

**2A (Developer 1):** Create a branch named `set-quantity`. In `shop/cart.py`, add a `set_quantity(sku, quantity)` method to `Cart` that sets an item's quantity directly, removes the item when quantity is 0, and respects `MAX_PER_SKU`. Add tests in `tests/test_cart.py` and run the tests.

**2B (Developer 2):** Create a branch named `item-count`. In `shop/cart.py`, add an `item_count()` method to `Cart` that returns the total number of units in the cart, and an `is_empty()` method. Add tests in `tests/test_cart.py` and run the tests.

### Pair 3: different files (expect no flag)

**3A (Developer 1):** Create a branch named `delete-account`. In `shop/users.py`, add a `delete_account(email)` function that raises `ValueError` if the account doesn't exist. Add a test in a new file `tests/test_users.py` and run the tests.

**3B (Developer 2):** Create a branch named `product-search`. In `shop/catalog.py`, add a `search(text)` function that returns the SKUs whose product name contains `text`, ignoring case. Add a test in a new file `tests/test_catalog.py` and run the tests.

### Landing a flag

After a pair's flag appears, tell **Developer 1's** agent (the machine with push access):

> Commit your changes and push your branch.

The flag moves to **landed** and Developer 2 is told to rebase. Once both sessions end (`/exit`), the flag closes.

## Reset between runs

```bash
git checkout main && git checkout -- . && git clean -fd
```
