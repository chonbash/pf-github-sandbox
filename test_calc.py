import unittest
from calc import abs_diff, add, mul


class CalculatorTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-2, 3), 1)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)

    def test_mul_positive(self):
        self.assertEqual(mul(2, 3), 6)

    def test_mul_negative(self):
        self.assertEqual(mul(-2, 3), -6)

    def test_mul_zero(self):
        self.assertEqual(mul(0, 5), 0)

    def test_abs_diff_positive(self):
        self.assertEqual(abs_diff(3, 5), 2)
        self.assertEqual(abs_diff(5, 3), 2)

    def test_abs_diff_negative(self):
        self.assertEqual(abs_diff(-3, -5), 2)
        self.assertEqual(abs_diff(-5, -3), 2)
        self.assertEqual(abs_diff(-3, 5), 8)
        self.assertEqual(abs_diff(5, -3), 8)

    def test_abs_diff_equal(self):
        self.assertEqual(abs_diff(4, 4), 0)
        self.assertEqual(abs_diff(-4, -4), 0)

    def test_abs_diff_zero(self):
        self.assertEqual(abs_diff(0, 0), 0)
        self.assertEqual(abs_diff(0, 7), 7)
        self.assertEqual(abs_diff(7, 0), 7)
        self.assertEqual(abs_diff(0, -7), 7)
        self.assertEqual(abs_diff(-7, 0), 7)


if __name__ == '__main__':
    unittest.main()
