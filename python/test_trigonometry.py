import math
import unittest
from trigonometry import (sin, cos, tan, asin, acos, atan,
                          degrees_to_radians, radians_to_degrees, calculate)

class TrigonometryTests(unittest.TestCase):
    def test_sin_30(self): self.assertAlmostEqual(sin(30),0.5)
    def test_cos_60(self): self.assertAlmostEqual(cos(60),0.5)
    def test_tan_45(self): self.assertAlmostEqual(tan(45),1.0)
    def test_radians(self): self.assertAlmostEqual(sin(math.pi/6,"radians"),0.5)
    def test_inverse_sine(self): self.assertAlmostEqual(asin(0.5),30)
    def test_inverse_cosine(self): self.assertAlmostEqual(acos(0.5),60)
    def test_inverse_tangent(self): self.assertAlmostEqual(atan(1),45)
    def test_degree_radian_conversion(self): self.assertAlmostEqual(degrees_to_radians(180),math.pi)
    def test_radian_degree_conversion(self): self.assertAlmostEqual(radians_to_degrees(math.pi),180)
    def test_tangent_undefined(self):
        with self.assertRaises(ValueError): tan(90)
    def test_inverse_domain(self):
        with self.assertRaises(ValueError): asin(1.1)
    def test_dispatch(self): self.assertAlmostEqual(calculate("cos",60),0.5)

if __name__=="__main__": unittest.main()
