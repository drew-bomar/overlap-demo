"""Which users have already redeemed which discount codes."""

REDEMPTIONS = set()  # (email, code) pairs


def has_redeemed(email, code):
    """True if `email` has already used `code`."""
    return (email, code) in REDEMPTIONS


def record_redemption(email, code):
    """Mark `code` as used by `email`."""
    REDEMPTIONS.add((email, code))
