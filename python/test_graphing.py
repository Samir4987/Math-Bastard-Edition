import math
import unittest
from graphing import compile_function, sample_function, calculate_at

class GraphingTests(unittest.TestCase):
    def test_polynomial(self):
        f=compile_function("x^2 + 2*x + 1")
        self.assertEqual(f(2),9)
    def test_functions(self):
        self.assertAlmostEqual(compile_function("sin(pi/2)")(0),1)
        self.assertAlmostEqual(compile_function("sqrt(x)")(9),3)
        self.assertEqual(compile_function("abs(x)")(-4),4)
        self.assertAlmostEqual(compile_function("log(e)")(0),1)
    def test_sample(self):
        points=sample_function("x^2",-2,2,4)
        self.assertEqual(len(points),5)
        self.assertEqual(points[2],(0.0,0.0))
    def test_undefined_points(self):
        points=sample_function("1/x",-1,1,2)
        self.assertIsNone(points[1][1])
    def test_calculate_at(self):
        self.assertEqual(calculate_at("3*x",4),12)
    def test_reject_unknown_name(self):
        with self.assertRaises(ValueError): calculate_at("secret(x)",1)
    def test_reject_code(self):
        with self.assertRaises(ValueError): compile_function("__import__('os')")
    def test_bad_range(self):
        with self.assertRaises(ValueError): sample_function("x",2,2)
    def test_bad_sample_count(self):
        with self.assertRaises(ValueError): sample_function("x",0,1,1)

if __name__=="__main__": unittest.main()
