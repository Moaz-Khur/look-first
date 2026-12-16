import unittest

from delivery import delivery_charge, vat


class DeliveryTest(unittest.TestCase):
    def test_small_basket_pays(self):
        self.assertEqual(delivery_charge(20), 4.95)

    def test_exactly_fifty_is_free(self):
        self.assertEqual(delivery_charge(50), 0)

    def test_vat(self):
        self.assertEqual(vat(100), 23.0)


if __name__ == "__main__":
    unittest.main()
