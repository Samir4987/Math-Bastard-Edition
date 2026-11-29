import unittest
from operations_research import hungarian, transportation, integer_programming, OperationsResearchError


class TestOperationsResearch(unittest.TestCase):
    def test_hungarian_square(self):
        result = hungarian([[9, 2, 7], [6, 4, 3], [5, 8, 1]])
        self.assertEqual(result["total_cost"], 9)
        self.assertEqual(len(result["assignments"]), 3)

    def test_hungarian_rectangular(self):
        result = hungarian([[4, 1, 3], [2, 0, 5]])
        self.assertEqual(result["total_cost"], 3)
        self.assertEqual(len(result["assignments"]), 2)

    def test_transportation_balanced(self):
        result = transportation([[2, 3, 1], [5, 4, 8]], [30, 40], [20, 30, 20])
        self.assertAlmostEqual(result["total_cost"], 150)
        self.assertEqual(len(result["plan"]), 2)

    def test_transportation_dummy_destination(self):
        result = transportation([[2, 1]], [8], [3, 2])
        self.assertTrue(result["dummy_destination"])
        self.assertAlmostEqual(sum(map(sum, result["plan"])), 8)

    def test_integer_programming(self):
        result = integer_programming((3, 5), ["1,0,<=,4", "0,1,<=,6", "3,2,<=,18"],
                                     (0, 20), (0, 20), "max")
        self.assertEqual(result["optimal_value"], 36)
        self.assertIn((2, 6, 36.0), result["optimal_points"])

    def test_invalid_assignment(self):
        with self.assertRaises(OperationsResearchError):
            hungarian([[1, 2], [3]])

    def test_no_integer_solution(self):
        with self.assertRaises(OperationsResearchError):
            integer_programming((1, 1), ["1,0,=,0.5"], (0, 2), (0, 2))


if __name__ == "__main__":
    unittest.main()
