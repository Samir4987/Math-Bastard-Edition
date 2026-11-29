import unittest
from fractions import Fraction
from probability import (single_event, complement, union, intersection,
                         conditional_a_given_b, experimental, calculate)

class ProbabilityTests(unittest.TestCase):
    def test_single(self): self.assertEqual(single_event(10,3),Fraction(3,10))
    def test_complement(self): self.assertEqual(complement(10,3),Fraction(7,10))
    def test_union(self): self.assertEqual(union(10,3,4,1),Fraction(3,5))
    def test_intersection(self): self.assertEqual(intersection(10,3,4,1),Fraction(1,10))
    def test_conditional(self): self.assertEqual(conditional_a_given_b(10,3,4,1),Fraction(1,4))
    def test_empirical(self): self.assertEqual(experimental(20,7),Fraction(7,20))
    def test_reject_impossible_union(self):
        with self.assertRaises(ValueError): union(5,4,4,0)
    def test_reject_overlap_too_large(self):
        with self.assertRaises(ValueError): intersection(10,2,3,4)
    def test_conditional_zero_denominator(self):
        with self.assertRaises(ValueError): conditional_a_given_b(10,3,0,0)
    def test_reject_fractional_counts(self):
        with self.assertRaises(ValueError): single_event(10,2.5)
    def test_dispatch(self): self.assertEqual(calculate("single",total=8,favourable=2),Fraction(1,4))

if __name__=="__main__": unittest.main()
