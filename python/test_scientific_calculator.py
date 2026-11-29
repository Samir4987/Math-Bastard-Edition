import unittest
from scientific_calculator import calculate, ScientificError

class ScientificCalculatorTests(unittest.TestCase):
    def test_arithmetic_and_power(self):
        self.assertAlmostEqual(calculate("2+3*4"), 14)
        self.assertAlmostEqual(calculate("2^3"), 8)
    def test_constants_and_functions(self):
        self.assertAlmostEqual(calculate("sqrt(81)+log(100)"), 11)
        self.assertAlmostEqual(calculate("ln(e)"), 1)
    def test_degrees_and_radians(self):
        self.assertAlmostEqual(calculate("sin(30)", "deg"), .5)
        self.assertAlmostEqual(calculate("sin(pi/6)", "rad"), .5)
    def test_inverse_trig(self):
        self.assertAlmostEqual(calculate("asin(1)", "deg"), 90)
    def test_factorial(self):
        self.assertAlmostEqual(calculate("factorial(5)"), 120)
    def test_ans(self):
        self.assertAlmostEqual(calculate("Ans*2", ans=7), 14)
    def test_division_by_zero(self):
        with self.assertRaises(ScientificError): calculate("1/0")
    def test_rejects_code(self):
        with self.assertRaises(ScientificError): calculate("__import__('os')")
    def test_domain_error(self):
        with self.assertRaises(ScientificError): calculate("sqrt(-1)")

if __name__ == "__main__":
    unittest.main()
