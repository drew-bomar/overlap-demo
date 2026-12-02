"""Turning a cart into a charge."""

TAX_RATE = 0.08


def calculate_total(cart):
    """Subtotal plus tax, in cents."""
    subtotal = cart.subtotal_cents()
    return subtotal + round(subtotal * TAX_RATE)


def charge(cart, card_number):
    """Pretend to charge a card; returns a receipt dict."""
    if len(card_number) != 16 or not card_number.isdigit():
        raise ValueError("Invalid card number")
    return {"amount_cents": calculate_total(cart), "last4": card_number[-4:]}
