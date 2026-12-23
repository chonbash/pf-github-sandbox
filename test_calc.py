import unittest
from calc import add, mul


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

    def test_intentional_red_probe(self):
        # synthetic red-CI probe for D-001: intentionally fails sandbox-tests
        self.assertEqual(add(1, 1), 3)


if __name__ == '__main__':
    unittest.main()
