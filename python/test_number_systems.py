import unittest
import number_systems as ns

class NumberSystemTests(unittest.TestCase):
    def test_binary_to_decimal(self):
        self.assertEqual(ns.convert("1010", 2, 10)[0], "10")
    def test_decimal_to_hex(self):
        self.assertEqual(ns.convert("255", 10, 16)[0], "FF")
    def test_octal_fraction(self):
        self.assertEqual(ns.convert("10.4", 8, 10)[0], "8.5")
    def test_hex_fraction(self):
        self.assertEqual(ns.convert("A.F", 16, 10)[0], "10.9375")
    def test_quinary_to_decimal(self):
        self.assertEqual(ns.convert("24", 5, 10)[0], "14")
    def test_decimal_to_quinary(self):
        self.assertEqual(ns.convert("14", 10, 5)[0], "24")
    def test_quinary_fraction(self):
        self.assertEqual(ns.convert("0.2", 5, 10)[0], "0.4")
    def test_quinary_addition(self):
        self.assertEqual(ns.calculate("13", "4", "+", 5)[0], "22")
    def test_rejects_quinary_digit_five(self):
        with self.assertRaises(ValueError):
            ns.parse_number("5", 5)
    def test_binary_addition(self):
        self.assertEqual(ns.calculate("101", "11", "+", 2)[0], "1000")
    def test_hex_multiplication(self):
        self.assertEqual(ns.calculate("A", "2", "*", 16)[0], "14")
    def test_division(self):
        self.assertEqual(ns.calculate("1", "10", "/", 2)[0], "0.1")
    def test_empty_decimal_point(self):
        with self.assertRaises(ValueError):
            ns.parse_number(".", 10)
    def test_invalid_digit(self):
        with self.assertRaises(ValueError):
            ns.parse_number("102", 2)
    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            ns.calculate("10", "0", "/", 2)

if __name__ == "__main__":
    unittest.main()
