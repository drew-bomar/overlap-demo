"""Turning a cart into a charge."""

from shop.discounts import apply_discount
from shop.redemptions import record_redemption

TAX_RATE = 0.08
LOYALTY_DISCOUNT_PERCENTS = {"silver": 5, "gold": 10}


def calculate_total(cart, loyalty_tier=None):
    """Subtotal (after the cart's discount code and `loyalty_tier` discount, if any) plus tax, in cents."""
    subtotal = cart.subtotal_cents()
    if cart.discount_code is not None:
        subtotal = apply_discount(subtotal, cart.discount_code, cart.discount_email)
    if loyalty_tier is not None:
        if loyalty_tier not in LOYALTY_DISCOUNT_PERCENTS:
            raise ValueError(f"Unknown loyalty tier: {loyalty_tier}")
        subtotal -= round(subtotal * LOYALTY_DISCOUNT_PERCENTS[loyalty_tier] / 100)
    return subtotal + round(subtotal * TAX_RATE)


def charge(cart, card_number, loyalty_tier=None):
    """Pretend to charge a card; returns a receipt dict and redeems the cart's discount code."""
    if len(card_number) != 16 or not card_number.isdigit():
        raise ValueError("Invalid card number")
    receipt = {"amount_cents": calculate_total(cart, loyalty_tier), "last4": card_number[-4:]}
    if cart.discount_code is not None:
        record_redemption(cart.discount_email, cart.discount_code)
    return receipt
