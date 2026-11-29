import unittest
from matrices import add, subtract, multiply, transpose, determinant, inverse, rref, solve

class MatrixTests(unittest.TestCase):
    def test_add(self): self.assertEqual(add([[1,2]],[[3,4]]),[[4,6]])
    def test_subtract(self): self.assertEqual(subtract([[5,4]],[[2,1]]),[[3,3]])
    def test_multiply(self): self.assertEqual(multiply([[1,2],[3,4]],[[5,6],[7,8]]),[[19,22],[43,50]])
    def test_transpose(self): self.assertEqual(transpose([[1,2,3],[4,5,6]]),[[1,4],[2,5],[3,6]])
    def test_determinant(self): self.assertAlmostEqual(determinant([[1,2],[3,4]]),-2)
    def test_inverse(self):
        got=inverse([[1,2],[3,4]])
        self.assertAlmostEqual(got[0][0],-2); self.assertAlmostEqual(got[1][1],-0.5)
    def test_rref(self):
        got=rref([[1,2],[3,4]])
        self.assertAlmostEqual(got[0][0],1); self.assertAlmostEqual(got[1][1],1)
    def test_solve(self): self.assertEqual(solve([[2,1],[1,-1]],[[5],[1]]),[[2.0],[1.0]])
    def test_bad_dimensions(self):
        with self.assertRaises(ValueError): add([[1,2]],[[1],[2]])
    def test_singular_inverse(self):
        with self.assertRaises(ValueError): inverse([[1,2],[2,4]])

if __name__=="__main__": unittest.main()
