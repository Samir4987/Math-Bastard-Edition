import unittest
from calculus import derivative, antiderivative, evaluate, definite_integral, calculate

class CalculusTests(unittest.TestCase):
    def test_derivative(self): self.assertEqual(derivative([3,0,2]),[0.0,4.0])
    def test_constant_derivative(self): self.assertEqual(derivative([7]),[0.0])
    def test_antiderivative(self): self.assertEqual(antiderivative([3,0,2]),[0.0,3.0,0.0,2/3])
    def test_evaluate(self): self.assertEqual(evaluate([3,0,2],2),11)
    def test_definite_integral(self): self.assertAlmostEqual(definite_integral([0,0,1],0,2),8/3)
    def test_slope_operation(self): self.assertEqual(calculate([3,0,2],"slope",x=2)[0],8)
    def test_reject_large_degree(self):
        with self.assertRaises(ValueError): derivative([1]*22)
    def test_invalid_operation(self):
        with self.assertRaises(ValueError): calculate([1],"limits")

if __name__=="__main__": unittest.main()
