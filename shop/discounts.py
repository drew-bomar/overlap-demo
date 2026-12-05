"""Discount codes and applying them to a subtotal."""

from datetime import date

from shop.redemptions import has_redeemed

# "percent" amounts are percentages, "flat" amounts are cents; codes work through expires_at.
DISCOUNTS = {
    "SAVE10": {"kind": "percent", "amount": 10, "expires_at": date(2027, 6, 30)},
    "FLAT5": {"kind": "flat", "amount": 500, "expires_at": date(2027, 6, 30)},
}


def validate_code(code, email, today=None):
    """Raise ValueError if `code` is unknown, expired, or already used by `email`."""
    if code not in DISCOUNTS:
        raise ValueError(f"Unknown discount code: {code}")
    if (today or date.today()) > DISCOUNTS[code]["expires_at"]:
        raise ValueError(f"Discount code has expired: {code}")
    if has_redeemed(email, code):
        raise ValueError(f"Discount code already used: {code}")


def apply_discount(subtotal_cents, code, email, today=None):
    """Subtotal after `email` applies `code`, in cents; raises ValueError if the code can't be used."""
    validate_code(code, email, today)
    discount = DISCOUNTS[code]
    if discount["kind"] == "percent":
        discounted = subtotal_cents - round(subtotal_cents * discount["amount"] / 100)
    else:
        discounted = subtotal_cents - discount["amount"]
    return max(discounted, 0)
