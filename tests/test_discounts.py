import unittest
from datetime import date

from shop.billing import calculate_total, charge
from shop.cart import Cart
from shop.discounts import apply_discount
from shop.redemptions import REDEMPTIONS, record_redemption

EMAIL = "ada@example.com"
CARD = "4242424242424242"


class DiscountTests(unittest.TestCase):
    def setUp(self):
        REDEMPTIONS.clear()

    def test_percent_discount(self):
        self.assertEqual(apply_discount(2400, "SAVE10", EMAIL), 2160)

    def test_flat_discount(self):
        self.assertEqual(apply_discount(2400, "FLAT5", EMAIL), 1900)

    def test_flat_discount_never_below_zero(self):
        self.assertEqual(apply_discount(300, "FLAT5", EMAIL), 0)

    def test_unknown_code_rejected(self):
        with self.assertRaises(ValueError):
            apply_discount(2400, "BOGUS", EMAIL)

    def test_code_usable_on_expiry_date(self):
        self.assertEqual(apply_discount(2400, "SAVE10", EMAIL, today=date(2027, 6, 30)), 2160)

    def test_expired_code_rejected(self):
        with self.assertRaisesRegex(ValueError, "expired"):
            apply_discount(2400, "SAVE10", EMAIL, today=date(2027, 7, 1))

    def test_used_code_rejected_for_same_user(self):
        record_redemption(EMAIL, "SAVE10")
        with self.assertRaisesRegex(ValueError, "already used"):
            apply_discount(2400, "SAVE10", EMAIL)

    def test_used_code_still_works_for_other_user(self):
        record_redemption(EMAIL, "SAVE10")
        self.assertEqual(apply_discount(2400, "SAVE10", "bob@example.com"), 2160)

    def test_used_code_does_not_block_other_codes(self):
        record_redemption(EMAIL, "SAVE10")
        self.assertEqual(apply_discount(2400, "FLAT5", EMAIL), 1900)


class CartCodeTests(unittest.TestCase):
    def setUp(self):
        REDEMPTIONS.clear()

    def test_total_applies_discount_before_tax(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        cart.apply_code("SAVE10", EMAIL)
        self.assertEqual(calculate_total(cart), 2333)

    def test_loyalty_discount_applies_after_code(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        cart.apply_code("SAVE10", EMAIL)
        self.assertEqual(calculate_total(cart, loyalty_tier="silver"), 2216)

    def test_total_without_code_unchanged(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        self.assertEqual(calculate_total(cart), 2592)

    def test_apply_unknown_code_rejected(self):
        with self.assertRaises(ValueError):
            Cart().apply_code("BOGUS", EMAIL)

    def test_apply_used_code_rejected(self):
        record_redemption(EMAIL, "FLAT5")
        cart = Cart()
        with self.assertRaises(ValueError):
            cart.apply_code("FLAT5", EMAIL)
        self.assertIsNone(cart.discount_code)

    def test_charge_redeems_code_once_per_user(self):
        cart = Cart()
        cart.add("MUG-01", 2)
        cart.apply_code("SAVE10", EMAIL)
        self.assertEqual(charge(cart, CARD)["amount_cents"], 2333)

        second = Cart()
        second.add("MUG-01", 2)
        with self.assertRaisesRegex(ValueError, "already used"):
            second.apply_code("SAVE10", EMAIL)

    def test_failed_charge_does_not_redeem(self):
        cart = Cart()
        cart.add("MUG-01")
        cart.apply_code("SAVE10", EMAIL)
        with self.assertRaises(ValueError):
            charge(cart, "123")
        Cart().apply_code("SAVE10", EMAIL)
