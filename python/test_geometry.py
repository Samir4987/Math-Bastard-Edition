import math
import unittest
from geometry import *

class GeometryTests(unittest.TestCase):
    def test_square(self):
        self.assertEqual(square_area(4),16)
        self.assertEqual(square_perimeter(4),16)
    def test_rectangle(self):
        self.assertEqual(rectangle_area(4,5),20)
        self.assertEqual(rectangle_perimeter(4,5),18)
    def test_triangle(self):
        self.assertEqual(triangle_area(8,3),12)
        self.assertEqual(triangle_perimeter(3,4,5),12)
        self.assertAlmostEqual(heron_area(3,4,5),6)
    def test_invalid_triangle(self):
        with self.assertRaises(ValueError): heron_area(1,2,8)
    def test_circle(self):
        self.assertAlmostEqual(circle_area(2),4*math.pi)
        self.assertAlmostEqual(circle_circumference(2),4*math.pi)
    def test_cube_cuboid(self):
        self.assertEqual(cube_volume(3),27)
        self.assertEqual(cube_surface_area(3),54)
        self.assertEqual(cuboid_volume(2,3,4),24)
        self.assertEqual(cuboid_surface_area(2,3,4),52)
    def test_sphere(self):
        self.assertAlmostEqual(sphere_volume(3),36*math.pi)
        self.assertAlmostEqual(sphere_surface_area(3),36*math.pi)
    def test_cylinder_cone(self):
        self.assertAlmostEqual(cylinder_volume(2,5),20*math.pi)
        self.assertAlmostEqual(cylinder_surface_area(2,5),28*math.pi)
        self.assertAlmostEqual(cone_volume(3,4),12*math.pi)
        self.assertAlmostEqual(cone_surface_area(3,5),24*math.pi)
    def test_right_triangle(self):
        self.assertEqual(hypotenuse(3,4),5)
        self.assertEqual(missing_leg(5,4),3)
    def test_coordinates(self):
        self.assertEqual(distance(0,0,3,4),5)
        self.assertEqual(midpoint(0,2,4,6),(2,4))
    def test_dispatch(self):
        self.assertEqual(calculate("rectangle_area",2,6),12)
    def test_bad_dimensions(self):
        with self.assertRaises(ValueError): circle_area(-1)

if __name__=="__main__": unittest.main()
