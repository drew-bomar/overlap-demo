"""Products the shop sells, keyed by SKU."""

PRODUCTS = {
    "MUG-01": {"name": "Coffee mug", "price_cents": 1200},
    "TEE-02": {"name": "T-shirt", "price_cents": 2500},
    "STK-03": {"name": "Sticker pack", "price_cents": 500},
}


def get_product(sku):
    """Look up a product by SKU; raises KeyError if it doesn't exist."""
    return PRODUCTS[sku]
