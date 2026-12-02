import unittest

from shop.billing import calculate_total, charge
from shop.cart import Cart


class ShopTests(unittest.TestCase):
    def test_total_includes_tax(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        self.assertEqual(calculate_total(cart), 2592)

    def test_charge_returns_receipt(self):
        cart = Cart()
        cart.add("STK-03")
        receipt = charge(cart, "4242424242424242")
        self.assertEqual(receipt["last4"], "4242")

    def test_bad_card_rejected(self):
        with self.assertRaises(ValueError):
            charge(Cart(), "123")


if __name__ == "__main__":
    unittest.main()
