import unittest
from decimal import Decimal
from src.order_total import calculate_total


class OrderTotalTests(unittest.TestCase):
    def test_discount_and_delivery(self):
        self.assertEqual(calculate_total("100", "10", "5"), Decimal("95.00"))

    def test_zero(self):
        self.assertEqual(calculate_total(0), Decimal("0.00"))

    def test_rounding(self):
        self.assertEqual(calculate_total("0.015"), Decimal("0.02"))

    def test_invalid_amounts(self):
        for args in [(-1, 0, 0), (1, 0, -1), (1, -1, 0), (1, 101, 0), ("abc", 0, 0), ("NaN", 0, 0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                calculate_total(*args)


if __name__ == "__main__":
    unittest.main()
