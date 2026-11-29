import math
import unittest
from optimization import compile_objective, golden_section_search, gradient_descent


class OptimizationTests(unittest.TestCase):
    def test_restricted_objective(self):
        f = compile_objective("sin(x)+x^2")
        self.assertAlmostEqual(f(x=0), 0)
        with self.assertRaises(ValueError):
            compile_objective("__import__('os').system('echo bad')")

    def test_golden_minimum(self):
        r = golden_section_search("(x-3)^2+2", 0, 6)
        self.assertAlmostEqual(r["x"], 3, places=6)
        self.assertAlmostEqual(r["value"], 2, places=8)

    def test_golden_maximum(self):
        r = golden_section_search("-(x-2)^2+5", 0, 4, goal="max")
        self.assertAlmostEqual(r["x"], 2, places=6)
        self.assertAlmostEqual(r["value"], 5, places=8)

    def test_golden_invalid_goal(self):
        with self.assertRaises(ValueError):
            golden_section_search("x^2", -1, 1, goal="middle")

    def test_gradient_descent_one_variable(self):
        r = gradient_descent("(x-4)^2+1", [0], learning_rate=0.2)
        self.assertAlmostEqual(r["point"][0], 4, places=4)
        self.assertAlmostEqual(r["value"], 1, places=7)

    def test_gradient_descent_two_variables(self):
        r = gradient_descent("(x-2)^2+(y+1)^2", [0, 0], learning_rate=0.2)
        self.assertAlmostEqual(r["point"][0], 2, places=4)
        self.assertAlmostEqual(r["point"][1], -1, places=4)
        self.assertAlmostEqual(r["value"], 0, places=7)

    def test_gradient_descent_bad_start(self):
        with self.assertRaises(ValueError):
            gradient_descent("x^2", [1, 2, 3])

    def test_bad_tolerance(self):
        with self.assertRaises(ValueError):
            golden_section_search("x^2", -1, 1, tol=0)


if __name__ == "__main__":
    unittest.main()
