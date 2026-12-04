import unittest
 
from checkout import Checkout
 
 
class TestCheckout(unittest.TestCase):
    def setUp(self):
        self.checkout = Checkout()
 
    def tearDown(self):
        self.checkout = None
 
    # Project 1: TC-01 through TC-33
 
    def test_tc_01_shipping_below_threshold(self):
        checkout = self.checkout
        checkout.add_item("Item", 49.99, 1)
        summary = checkout.calculate_summary()
        self.assertEqual(summary["shipping"], 5.99)
        self.assertEqual(summary["tax"], 4.00)
        self.assertEqual(summary["total"], 59.98)
 
    def test_tc_02_shipping_at_threshold(self):
        checkout = self.checkout
        checkout.add_item("Item", 50.00, 1)
        summary = checkout.calculate_summary()
        self.assertEqual(summary["shipping"], 0.00)
        self.assertEqual(summary["tax"], 4.00)
        self.assertEqual(summary["total"], 54.00)
 
    def test_tc_03_shipping_above_threshold(self):
        checkout = self.checkout
        checkout.add_item("Item", 50.01, 1)
        summary = checkout.calculate_summary()
        self.assertEqual(summary["shipping"], 0.00)
        self.assertEqual(summary["total"], 54.01)
 
    def test_tc_04_coupon_drops_below_shipping_threshold(self):
        checkout = self.checkout
        checkout.add_item("Item", 55.00, 1)
        checkout.apply_coupon("SAVE10")
        summary = checkout.calculate_summary()
        self.assertEqual(summary["discounted_subtotal"], 49.50)
        self.assertEqual(summary["shipping"], 5.99)
 
    def test_tc_05_valid_minimum_price_item(self):
        checkout = self.checkout
        checkout.add_item("Book", 0.01, 1)
        summary = checkout.calculate_summary()
        self.assertIn("book", checkout.cart)
        self.assertEqual(summary["total"], 6.00)
 
    def test_tc_06_apply_save10(self):
        checkout = self.checkout
        checkout.apply_coupon("SAVE10")
        self.assertEqual(checkout.coupon_code, "SAVE10")
        self.assertEqual(checkout.discount_percent, 0.10)
 
    def test_tc_07_apply_save20(self):
        checkout = self.checkout
        checkout.apply_coupon("SAVE20")
        self.assertEqual(checkout.coupon_code, "SAVE20")
        self.assertEqual(checkout.discount_percent, 0.20)
 
    def test_tc_08_apply_half(self):
        checkout = self.checkout
        checkout.apply_coupon("HALF")
        self.assertEqual(checkout.coupon_code, "HALF")
        self.assertEqual(checkout.discount_percent, 0.50)
 
    def test_tc_09_coupon_normalization(self):
        checkout = self.checkout
        checkout.apply_coupon("save10")
        self.assertEqual(checkout.coupon_code, "SAVE10")
        self.assertEqual(checkout.discount_percent, 0.10)
 
    def test_tc_10_invalid_coupon_string(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.apply_coupon("bogustrogus")
 
    def test_tc_11_empty_coupon_string(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.apply_coupon("")
 
    def test_tc_12_non_string_coupon(self):
        checkout = self.checkout
        with self.assertRaises(TypeError):
            checkout.apply_coupon(123)
 
    def test_tc_13_zero_price(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item("Item", 0.00, 1)
 
    def test_tc_14_negative_price(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item("Item", -5.00, 1)
 
    def test_tc_15_zero_quantity(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item("Item", 10.00, 0)
 
    def test_tc_16_negative_quantity(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item("Item", 10.00, -2)
 
    def test_tc_17_non_integer_quantity(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item("Item", 10.00, 1.5)
 
    def test_tc_18_empty_item_name(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item("", 10.00, 1)
 
    def test_tc_19_whitespace_only_item_name(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item(" ", 10.00, 1)
 
    def test_tc_20_non_string_item_name(self):
        checkout = self.checkout
        with self.assertRaises(ValueError):
            checkout.add_item(123, 10.00, 1)
 
    def test_tc_21_remove_absent_item(self):
        checkout = self.checkout
        with self.assertRaises(KeyError):
            checkout.remove_item("Laptop", 1)
 
    def test_tc_22_remove_zero_quantity(self):
        checkout = self.checkout
        checkout.add_item("Book", 10.00, 3)
        with self.assertRaises(ValueError):
            checkout.remove_item("Book", 0)
        self.assertEqual(checkout.cart["book"]["qty"], 3)
 
    def test_tc_23_remove_partial_quantity(self):
        checkout = self.checkout
        checkout.add_item("Book", 10.00, 3)
        checkout.remove_item("Book", 1)
        self.assertEqual(checkout.cart["book"]["qty"], 2)
 
    def test_tc_24_remove_stored_quantity(self):
        checkout = self.checkout
        checkout.add_item("Book", 10.00, 3)
        checkout.remove_item("Book", 3)
        self.assertNotIn("book", checkout.cart)
 
    def test_tc_25_remove_more_than_stored_quantity(self):
        checkout = self.checkout
        checkout.add_item("Book", 10.00, 3)
        checkout.remove_item("Book", 4)
        self.assertNotIn("book", checkout.cart)
 
    def test_tc_26_remove_none_quantity(self):
        checkout = self.checkout
        checkout.add_item("Book", 10.00, 3)
        checkout.remove_item("Book", None)
        self.assertNotIn("book", checkout.cart)
 
    def test_tc_27_clear_active_coupon(self):
        checkout = self.checkout
        checkout.apply_coupon("SAVE20")
        checkout.clear_coupon()
        self.assertIsNone(checkout.coupon_code)
        self.assertEqual(checkout.discount_percent, 0.0)
 
    def test_tc_28_clear_without_active_coupon(self):
        checkout = self.checkout
        checkout.clear_coupon()
        self.assertIsNone(checkout.coupon_code)
        self.assertEqual(checkout.discount_percent, 0.0)
 
    def test_tc_29_discount_rounding(self):
        checkout = self.checkout
        checkout.add_item("Item", 33.33, 1)
        checkout.apply_coupon("SAVE10")
        summary = checkout.calculate_summary()
        self.assertEqual(summary["discount"], 3.33)
 
    def test_tc_30_tax_rounding(self):
        checkout = self.checkout
        checkout.add_item("Item", 37.47, 1)
        summary = checkout.calculate_summary()
        self.assertEqual(summary["tax"], 3.00)
 
    def test_tc_31_empty_cart_summary(self):
        checkout = self.checkout
        summary = checkout.calculate_summary()
        self.assertEqual(summary["subtotal"], 0.0)
        self.assertEqual(summary["discount"], 0.0)
        self.assertEqual(summary["discounted_subtotal"], 0.0)
        self.assertEqual(summary["shipping"], 0.0)
        self.assertEqual(summary["tax"], 0.0)
        self.assertEqual(summary["total"], 0.0)
        self.assertIsNone(summary["coupon_applied"])
 
    def test_tc_32_duplicate_item_quantity_combines(self):
        checkout = self.checkout
        checkout.add_item("Book", 10.00, 1)
        checkout.add_item("book", 10.00, 2)
        self.assertEqual(len(checkout.cart), 1)
        self.assertEqual(checkout.cart["book"]["qty"], 3)
 
    def test_tc_33_trimmed_item_name(self):
        checkout = self.checkout
        checkout.add_item(" Book ", 10.00, 1)
        self.assertIn("book", checkout.cart)
        self.assertEqual(checkout.cart["book"]["name"], "Book")
 
    # Project 2: new test case introduced for loop coverage.
    def test_p2_tc01_multiple_cart_entries(self):
        checkout = self.checkout
        checkout.add_item("Book", 25.00, 1)
        checkout.add_item("Pen", 25.00, 1)
        summary = checkout.calculate_summary()
        self.assertEqual(summary["subtotal"], 50.00)
        self.assertEqual(summary["shipping"], 0.00)
        self.assertEqual(summary["tax"], 4.00)
        self.assertEqual(summary["total"], 54.00)
 
 
    # Projects 3 & 4: additional category and state tests.
    def test_p34_01_constructor_independence(self):
        c = self.checkout
        self.assertEqual(c.cart, {})
        self.assertIsNone(c.coupon_code)
        self.assertEqual(c.discount_percent, 0.0)
        self.assertEqual(c.FREE_SHIPPING_THRESHOLD, 50.0)
        self.assertEqual(c.SHIPPING_FEE, 5.99)
        self.assertEqual(c.TAX_RATE, 0.08)
        self.assertEqual(c.VALID_COUPONS,
                         {"SAVE10": .10, "SAVE20": .20, "HALF": .50})
        other = Checkout()
        c.add_item("Book", 10, 1)
        c.apply_coupon("SAVE10")
        self.assertEqual(other.cart, {})
        self.assertIsNone(other.coupon_code)
        self.assertEqual(other.discount_percent, 0.0)
 
    def test_p34_02_price_negative_boundary(self):
        c = self.checkout
        c.add_item("Book", 10, 1)
        before = c.cart.copy()
        with self.assertRaises(ValueError):
            c.add_item("Pen", -0.01, 1)
        self.assertEqual(c.cart, before)
 
    def test_p34_03_remove_inpoint(self):
        c = self.checkout
        c.add_item("Book", 10, 3)
        c.remove_item("Book", 2)
        self.assertEqual(c.cart["book"]["qty"], 1)
 
    def test_p34_04_replace_coupon(self):
        c = self.checkout
        c.add_item("Book", 50, 1)
        c.apply_coupon("SAVE10")
        c.apply_coupon(" SAVE20 ")
        self.assertEqual(c.coupon_code, "SAVE20")
        self.assertEqual(c.discount_percent, 0.20)
        self.assertEqual(c.calculate_summary()["total"], 49.19)
        self.assertEqual(c.cart["book"]["qty"], 1)
 
    def test_p34_05_empty_cart_active_coupon(self):
        c = self.checkout
        c.apply_coupon("HALF")
        summary = c.calculate_summary()
        self.assertEqual(summary, dict(subtotal=0.0, discount=0.0,
            discounted_subtotal=0.0, shipping=0.0, tax=0.0,
            total=0.0, coupon_applied="HALF"))
        self.assertEqual(c.discount_percent, 0.50)
 
    def test_p34_06_invalid_calls_preserve_state(self):
        from copy import deepcopy
        c = self.checkout
        c.add_item("Book", 10, 3)
        c.apply_coupon("SAVE10")
        before = deepcopy(c.cart), c.coupon_code, c.discount_percent
        for method, args, exc in [
            (c.add_item, ("", 10, 1), ValueError),
            (c.add_item, ("Book", 0, 1), ValueError),
            (c.add_item, ("Book", 10, 0), ValueError),
            (c.remove_item, ("Missing", 1), KeyError),
            (c.remove_item, ("Book", 0), ValueError),
            (c.apply_coupon, ("BAD",), ValueError),
            (c.apply_coupon, (123,), TypeError)]:
            with self.subTest(method=method.__name__, args=args):
                with self.assertRaises(exc):
                    method(*args)
                self.assertEqual((c.cart, c.coupon_code,
                                  c.discount_percent), before)
 
    def test_p34_07_all_events_no_coupon(self):
        c = self.checkout
        self.assertEqual(c.calculate_summary()["total"], 0)
        c.clear_coupon()
        self.assertIsNone(c.coupon_code)
        with self.assertRaises(KeyError):
            c.remove_item("Book")
        with self.assertRaises(ValueError):
            c.add_item("", 10, 1)
        with self.assertRaises(ValueError):
            c.apply_coupon("BAD")
        self.assertEqual(c.cart, {})
        self.assertIsNone(c.coupon_code)
        c.add_item("Book", 10, 3)
        self.assertEqual(c.cart["book"]["qty"], 3)
        c.add_item("book", 10, 1)
        self.assertEqual(c.cart["book"]["qty"], 4)
        c.add_item("Pen", 5, 1)
        self.assertEqual(len(c.cart), 2)
        c.remove_item("Book", 1)
        self.assertEqual(c.cart["book"]["qty"], 3)
        c.remove_item("Pen")
        self.assertEqual(len(c.cart), 1)
        with self.assertRaises(KeyError):
            c.remove_item("Missing")
        with self.assertRaises(ValueError):
            c.remove_item("Book", 0)
        with self.assertRaises(ValueError):
            c.add_item("Book", 0, 1)
        with self.assertRaises(ValueError):
            c.apply_coupon("BAD")
        self.assertEqual(c.cart["book"]["qty"], 3)
        self.assertIsNone(c.coupon_code)
        self.assertEqual(c.calculate_summary()["total"], 38.39)
        c.clear_coupon()
        self.assertEqual(c.discount_percent, 0)
        c.apply_coupon("SAVE10")
        self.assertEqual(c.discount_percent, 0.10)
        c.clear_coupon()
        self.assertEqual(c.discount_percent, 0)
        c.remove_item("Book", 3)
        self.assertEqual(c.cart, {})
        c.apply_coupon("SAVE10")
        self.assertEqual(c.coupon_code, "SAVE10")
        c.clear_coupon()
        self.assertIsNone(c.coupon_code)
 
    def test_p34_08_all_events_active_coupon(self):
        c = self.checkout
        c.apply_coupon("SAVE10")
        self.assertEqual(c.calculate_summary()["total"], 0)
        c.apply_coupon("SAVE20")
        self.assertEqual(c.discount_percent, 0.20)
        with self.assertRaises(KeyError):
            c.remove_item("Book")
        with self.assertRaises(ValueError):
            c.add_item("", 10, 1)
        with self.assertRaises(ValueError):
            c.apply_coupon("BAD")
        self.assertEqual(c.cart, {})
        self.assertEqual(c.coupon_code, "SAVE20")
        c.add_item("Book", 10, 3)
        self.assertEqual(c.cart["book"]["qty"], 3)
        c.add_item("book", 10, 1)
        c.add_item("Pen", 5, 1)
        self.assertEqual(len(c.cart), 2)
        c.remove_item("Book", 1)
        self.assertEqual(c.cart["book"]["qty"], 3)
        c.remove_item("Pen")
        self.assertEqual(len(c.cart), 1)
        with self.assertRaises(KeyError):
            c.remove_item("Missing")
        with self.assertRaises(ValueError):
            c.remove_item("Book", 0)
        with self.assertRaises(ValueError):
            c.add_item("Book", 0, 1)
        with self.assertRaises(ValueError):
            c.apply_coupon("BAD")
        self.assertEqual(c.cart["book"]["qty"], 3)
        self.assertEqual(c.coupon_code, "SAVE20")
        self.assertEqual(c.calculate_summary()["total"], 31.91)
        c.apply_coupon("HALF")
        self.assertEqual(c.discount_percent, 0.50)
        c.remove_item("Book", None)
        self.assertEqual(c.cart, {})
        self.assertEqual(c.coupon_code, "HALF")
        self.assertEqual(c.calculate_summary()["total"], 0)
        c.clear_coupon()
        self.assertIsNone(c.coupon_code)
 
    def test_p34_09_bool_quantity_rejected(self):
        c = self.checkout
        with self.assertRaises(ValueError):
            c.add_item("Book", 10, True)
        self.assertEqual(c.cart, {})
 
    def test_p34_10_fractional_removal_rejected(self):
        c = self.checkout
        c.add_item("Book", 10, 3)
        with self.assertRaises(ValueError):
            c.remove_item("Book", 1.5)
        self.assertEqual(c.cart["book"]["qty"], 3)
 
    def test_p34_11_nan_price_rejected(self):
        c = self.checkout
        with self.assertRaises(ValueError):
            c.add_item("Book", float("nan"), 1)
        self.assertEqual(c.cart, {})
 
    def test_p34_12_summary_is_read_only(self):
        from copy import deepcopy
        c = self.checkout
        c.add_item("Book", 25, 2)
        c.apply_coupon("SAVE10")
        before = deepcopy(c.cart), c.coupon_code, c.discount_percent
        first = c.calculate_summary()
        second = c.calculate_summary()
        self.assertEqual(first, second)
        self.assertEqual(first["total"], 54.59)
        self.assertEqual((c.cart, c.coupon_code, c.discount_percent), before)
        first["total"] = -1
        self.assertEqual(c.calculate_summary()["total"], 54.59)
 
 
if __name__ == "__main__":
    unittest.main(verbosity=2)
