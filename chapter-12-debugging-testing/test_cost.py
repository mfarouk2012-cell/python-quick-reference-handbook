import unittest
from shop_cost import total

class TestTotal(unittest.TestCase):
    def test_three(self):
        units = 3
        actual = total(units)
        self.assertEqual(actual, 12)

    def test_zero(self):
        self.assertEqual(total(0), 0)

    def test_negative(self):
        with self.assertRaises(ValueError):
            total(-1)
