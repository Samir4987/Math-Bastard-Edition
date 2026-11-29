import unittest
from differential_equations import (
    solve_separable, solve_first_order_linear, solve_second_order, solve
)


class DifferentialEquationTests(unittest.TestCase):
    def test_separable_power_case(self):
        result = solve_separable(2, 1, 0)
        self.assertIn("x^2", result["solution"])

    def test_separable_exponential_case(self):
        result = solve_separable(3, 0, 1)
        self.assertIn("exp(3", result["solution"])

    def test_separable_rejects_log_boundary(self):
        with self.assertRaises(ValueError):
            solve_separable(1, -1, 0)

    def test_first_order_general(self):
        result = solve_first_order_linear(2, 6)
        self.assertEqual(result["general_solution"], "y = 3 + C*exp(-2*x)")

    def test_first_order_ivp(self):
        result = solve_first_order_linear(2, 6, 5)
        self.assertAlmostEqual(result["constant"], 2)
        self.assertIn("2", result["particular_solution"])

    def test_first_order_zero_p(self):
        result = solve_first_order_linear(0, 4, 3)
        self.assertEqual(result["particular_solution"], "y = 4*x + 3")

    def test_second_order_distinct_roots(self):
        result = solve_second_order(3, 2)
        self.assertEqual(result["case"], "distinct_real")
        self.assertAlmostEqual(result["discriminant"], 1)

    def test_second_order_repeated_root(self):
        result = solve_second_order(2, 1)
        self.assertEqual(result["case"], "repeated_real")

    def test_second_order_complex_roots(self):
        result = solve_second_order(0, 4)
        self.assertEqual(result["case"], "complex_roots")

    def test_second_order_ivp_constants(self):
        result = solve_second_order(3, 2, 2, 0)
        c1, c2 = result["constants"]
        self.assertAlmostEqual(c1, 4)
        self.assertAlmostEqual(c2, -2)

    def test_requires_both_initial_derivatives(self):
        with self.assertRaises(ValueError):
            solve_second_order(1, 1, y0=2)

    def test_dispatcher(self):
        self.assertIn("solution", solve("separable", a=1, n=0, m=0))

    def test_rejects_nonfinite(self):
        with self.assertRaises(ValueError):
            solve_first_order_linear(float("nan"), 1)


if __name__ == "__main__":
    unittest.main()
