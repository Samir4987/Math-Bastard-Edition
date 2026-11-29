import unittest
from stats_lab import (mean, median, mode, data_range, variance,
                       standard_deviation, quartiles, frequency,
                       permutations, combinations, summary)

class StatisticsTests(unittest.TestCase):
    def setUp(self): self.data=[2,4,4,4,5,5,7,9]
    def test_mean(self): self.assertEqual(mean(self.data),5)
    def test_median(self): self.assertEqual(median(self.data),4.5)
    def test_mode(self): self.assertEqual(mode(self.data),[4.0])
    def test_no_mode(self): self.assertEqual(mode([1,2,3]),[])
    def test_range(self): self.assertEqual(data_range(self.data),7)
    def test_population_variance(self): self.assertEqual(variance([2,4,4,4,5,5,7,9]),4)
    def test_sample_variance(self): self.assertAlmostEqual(variance([1,2,3],True),1)
    def test_standard_deviation(self): self.assertAlmostEqual(standard_deviation([2,4,4,4,5,5,7,9]),2)
    def test_quartiles(self):
        q=quartiles([1,2,3,4,5,6,7,8])
        self.assertEqual((q["q1"],q["q2"],q["q3"],q["iqr"]),(2.5,4.5,6.5,4.0))
    def test_frequency(self): self.assertEqual(frequency([2,2,3]),{2.0:2,3.0:1})
    def test_permutations(self): self.assertEqual(permutations(5,2),20)
    def test_combinations(self): self.assertEqual(combinations(5,2),10)
    def test_sample_requires_two(self):
        with self.assertRaises(ValueError): variance([5],True)
    def test_invalid_counting(self):
        with self.assertRaises(ValueError): combinations(3,4)
    def test_empty(self):
        with self.assertRaises(ValueError): mean([])

if __name__=="__main__": unittest.main()
