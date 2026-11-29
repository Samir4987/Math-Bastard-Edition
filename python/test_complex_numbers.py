import unittest
from complex_numbers import calculate, format_complex, ComplexLabError

class ComplexNumbersTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate("add", 3, 2, 1, -4)["value"], complex(4, -2))
    def test_multiply(self):
        self.assertEqual(calculate("multiply", 1, 2, 3, 4)["value"], complex(-5, 10))
    def test_divide(self):
        self.assertAlmostEqual(calculate("divide", 1, 1, 1, -1)["value"].real, 0)
        self.assertAlmostEqual(calculate("divide", 1, 1, 1, -1)["value"].imag, 1)
    def test_divide_by_zero(self):
        with self.assertRaises(ComplexLabError): calculate("divide", 1, 2, 0, 0)
    def test_conjugate(self):
        self.assertEqual(calculate("conjugate", 3, -2)["value"], complex(3, 2))
    def test_modulus(self):
        self.assertEqual(calculate("modulus", 3, 4)["value"], 5)
    def test_argument(self):
        self.assertAlmostEqual(calculate("argument", 0, 1)["value"], 1.57079632679)
    def test_polar(self):
        self.assertEqual(calculate("polar", 3, 4)["value"]["modulus"], 5)
    def test_square_roots(self):
        roots = calculate("square_roots", -4, 0)["value"]
        self.assertEqual(set(roots), {2j, -2j})
    def test_power(self):
        self.assertEqual(calculate("power", 1, 1, exponent=2)["value"], 2j)
    def test_zero_negative_power(self):
        with self.assertRaises(ComplexLabError): calculate("power", 0, 0, exponent=-1)
    def test_format(self):
        self.assertEqual(format_complex(3-2j), "3.0 - 2.0i")

if __name__ == "__main__":
    unittest.main()
