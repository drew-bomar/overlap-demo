import unittest

from shop.billing import calculate_total, charge
from shop.cart import Cart


class ShopTests(unittest.TestCase):
    def test_total_includes_tax(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        self.assertEqual(calculate_total(cart), 2592)

    def test_silver_tier_gets_five_percent_off_before_tax(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        self.assertEqual(calculate_total(cart, loyalty_tier="silver"), 2462)

    def test_gold_tier_gets_ten_percent_off_before_tax(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        self.assertEqual(calculate_total(cart, loyalty_tier="gold"), 2333)

    def test_no_tier_means_no_loyalty_discount(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        self.assertEqual(calculate_total(cart, loyalty_tier=None), 2592)

    def test_unknown_tier_rejected(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        with self.assertRaises(ValueError):
            calculate_total(cart, loyalty_tier="platinum")

    def test_charge_applies_loyalty_tier(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        receipt = charge(cart, "4242424242424242", loyalty_tier="gold")
        self.assertEqual(receipt["amount_cents"], 2333)

    def test_remove_lowers_quantity_then_deletes(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        cart.remove("MUG-01")
        self.assertEqual(cart.items["MUG-01"], 1)
        cart.remove("MUG-01")
        self.assertNotIn("MUG-01", cart.items)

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
