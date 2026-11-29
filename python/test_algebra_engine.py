import unittest
import algebra_engine as alg

class AlgebraEngineTests(unittest.TestCase):
    def test_linear_equation(self):
        answer, _ = alg.run("equation", "2*x + 3 = 11")
        self.assertEqual(answer, "x = 4")

    def test_quadratic_equation(self):
        answer, _ = alg.run("equation", "x^2 - 5*x + 6 = 0")
        self.assertIn("x = 3", answer)
        self.assertIn("or x = 2", answer)

    def test_simultaneous_equations(self):
        answer, _ = alg.run("simultaneous", "2*x + y = 5", "x + y = 3")
        self.assertEqual(answer, "x = 2, y = 1")

    def test_simplification(self):
        answer, _ = alg.run("simplify", "2*x + 3*x - 4")
        self.assertEqual(answer, "5x - 4")

    def test_factorisation(self):
        answer, _ = alg.run("factor", "x^2 - 5*x + 6")
        self.assertEqual(answer, "1(x - 3)(x - 2)")

    def test_rejects_degree_above_two(self):
        with self.assertRaises(ValueError):
            alg.parse("x^3")

if __name__ == "__main__":
    unittest.main()
