import unittest
from fractions import Fraction as F
from linear_programming import solve, LinearProgrammingError

class LinearProgrammingTests(unittest.TestCase):
    def test_bounded_maximum(self):
        r = solve(3, 5, ["1,0,<=,4", "0,2,<=,12", "3,2,<=,18"])
        self.assertEqual(r["optimal_value"], F(36))
        self.assertEqual(r["optimal_points"], [(F(2), F(6), F(36))])
    def test_minimum(self):
        r = solve(1, 1, ["1,0,>=,2", "0,1,>=,3"], goal="min")
        self.assertEqual(r["optimal_value"], F(5))
    def test_equality_constraint(self):
        r = solve(1, 2, ["1,1,=,4", "1,0,>=,0", "0,1,>=,0"])
        self.assertEqual(r["optimal_value"], F(8))
    def test_nonnegative_default(self):
        r = solve(1, 1, ["1,1,<=,4"])
        self.assertIn((F(0), F(0), F(0)), r["vertices"])
    def test_infeasible(self):
        with self.assertRaises(LinearProgrammingError):
            solve(1, 1, ["1,0,<=,1", "1,0,>=,3"])
    def test_bad_relation(self):
        with self.assertRaises(LinearProgrammingError):
            solve(1, 1, ["1,1,<,4"])
    def test_bad_line(self):
        with self.assertRaises(LinearProgrammingError):
            solve(1, 1, ["1,2,3"])
    def test_fraction_exactness(self):
        r = solve("1/2", "1/3", ["1,0,<=,2", "0,1,<=,3"])
        self.assertEqual(r["optimal_value"], F(2))

if __name__ == "__main__":
    unittest.main()
