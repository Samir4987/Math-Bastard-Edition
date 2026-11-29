import unittest
import equation_solver as solver

class EquationSolverTests(unittest.TestCase):
    def test_linear(self):
        answer, _, check = solver.run("single", "2*x + 3 = 11")
        self.assertEqual(answer, "x = 4")
        self.assertIn("residual", check.lower())
    def test_quadratic(self):
        answer, _, _ = solver.run("single", "x^2 - 5*x + 6 = 0")
        self.assertIn("x = 3", answer)
        self.assertIn("x = 2", answer)
    def test_repeated_root(self):
        answer, _, _ = solver.run("single", "x^2 - 4*x + 4 = 0")
        self.assertIn("repeated root", answer)
    def test_no_real_roots(self):
        answer, _, _ = solver.run("single", "x^2 + 1 = 0")
        self.assertEqual(answer, "No real solutions.")
    def test_system(self):
        answer, _, check = solver.run("system", "2*x + y = 5", "x + y = 3")
        self.assertEqual(answer, "x = 2, y = 1")
        self.assertIn("Residuals", check)
    def test_reject_degree_three(self):
        with self.assertRaises(ValueError):
            solver.run("single", "x^3 = 1")
    def test_reject_variable_denominator(self):
        with self.assertRaises(ValueError):
            solver.run("single", "1/x = 2")
    def test_reject_y_in_single(self):
        with self.assertRaises(ValueError):
            solver.run("single", "x + y = 2")

if __name__ == "__main__":
    unittest.main()
