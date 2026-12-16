import unittest

from pricing import apply_discount, format_price


class PricingTest(unittest.TestCase):
    def test_ten_percent_off(self):
        self.assertEqual(apply_discount(120, 10), 108.0)

    def test_no_discount(self):
        self.assertEqual(apply_discount(45.5, 0), 45.5)

    def test_format(self):
        self.assertEqual(format_price(108), "£108.00")


if __name__ == "__main__":
    unittest.main()
