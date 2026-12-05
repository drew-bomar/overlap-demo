"""A shopping cart: SKUs and quantities."""

from shop.catalog import get_product
from shop.discounts import validate_code


class Cart:
    def __init__(self):
        """Start with an empty cart."""
        self.items = {}
        self.discount_code = None
        self.discount_email = None

    def add(self, sku, quantity=1):
        """Add `quantity` of a product; validates the SKU exists."""
        get_product(sku)
        self.items[sku] = self.items.get(sku, 0) + quantity

    def remove(self, sku, quantity=1):
        """Remove `quantity` of a product; drops the SKU when it reaches zero."""
        remaining = self.items[sku] - quantity
        if remaining > 0:
            self.items[sku] = remaining
        else:
            del self.items[sku]

    def apply_code(self, code, email):
        """Store a discount code for checkout; raises ValueError if `email` can't use it."""
        validate_code(code, email)
        self.discount_code = code
        self.discount_email = email

    def subtotal_cents(self):
        """Total price of everything in the cart, before tax."""
        return sum(get_product(sku)["price_cents"] * q for sku, q in self.items.items())
