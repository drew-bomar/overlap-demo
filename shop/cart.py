"""A shopping cart: SKUs and quantities."""

from shop.catalog import get_product


class Cart:
    def __init__(self):
        """Start with an empty cart."""
        self.items = {}

    def add(self, sku, quantity=1):
        """Add `quantity` of a product; validates the SKU exists."""
        get_product(sku)
        self.items[sku] = self.items.get(sku, 0) + quantity

    def subtotal_cents(self):
        """Total price of everything in the cart, before tax."""
        return sum(get_product(sku)["price_cents"] * q for sku, q in self.items.items())
