import math
import unittest
from numerical_methods import (
    bisection, newton_raphson, integrate_trapezoidal,
    integrate_simpson, euler_method, compile_function
)


class NumericalMethodsTests(unittest.TestCase):
    def test_restricted_function(self):
        f = compile_function("sin(x) + x^2")
        self.assertAlmostEqual(f(x=0), 0)
        with self.assertRaises(ValueError):
            compile_function("__import__('os').system('echo bad')")

    def test_bisection_sqrt_two(self):
        r = bisection("x^2-2", 1, 2, tol=1e-10)
        self.assertAlmostEqual(r["root"], math.sqrt(2), places=9)

    def test_bisection_endpoint(self):
        self.assertEqual(bisection("x", 0, 2)["root"], 0)

    def test_bisection_bad_bracket(self):
        with self.assertRaises(ValueError):
            bisection("x^2+1", -1, 1)

    def test_newton_sqrt_two(self):
        r = newton_raphson("x^2-2", "2*x", 1)
        self.assertAlmostEqual(r["root"], math.sqrt(2), places=8)

    def test_newton_zero_derivative(self):
        with self.assertRaises(ValueError):
            newton_raphson("x^2+1", "2*x", 0)

    def test_trapezoid_linear(self):
        r = integrate_trapezoidal("x", 0, 1, 10)
        self.assertAlmostEqual(r["value"], 0.5)

    def test_simpson_quadratic(self):
        r = integrate_simpson("x^2", 0, 1, 10)
        self.assertAlmostEqual(r["value"], 1/3)

    def test_simpson_requires_even_n(self):
        with self.assertRaises(ValueError):
            integrate_simpson("x", 0, 1, 3)

    def test_euler_exponential(self):
        r = euler_method("y", 0, 1, 0.1, 10)
        self.assertAlmostEqual(r["x"], 1)
        self.assertAlmostEqual(r["y"], 2.5937424601)

    def test_euler_two_variables(self):
        r = euler_method("x+y", 0, 1, 0.1, 2)
        self.assertEqual(len(r["points"]), 3)

    def test_bad_step_size(self):
        with self.assertRaises(ValueError):
            euler_method("x+y", 0, 1, 0, 10)


if __name__ == "__main__":
    unittest.main()
