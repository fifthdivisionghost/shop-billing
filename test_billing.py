import unittest

from billing import electricity_bill, format_receipt, make_bill


class BillingTests(unittest.TestCase):
    def test_no_discount_at_limit(self):
        self.assertEqual(make_bill([("a", 500, 2)])["payable"], 1000)

    def test_discount_above_limit(self):
        self.assertAlmostEqual(make_bill([("a", 600, 2)])["payable"], 1080)

    def test_receipt(self):
        self.assertIn("Payable", format_receipt([("pen", 10, 3)]))

    def test_electricity_slabs(self):
        self.assertEqual(electricity_bill(0), 0)
        self.assertEqual(electricity_bill(100), 300)
        self.assertEqual(electricity_bill(250), 1200)


if __name__ == "__main__":
    unittest.main()
