import unittest
from best_time_stock import max_profit

class TestBestTimeStock(unittest.TestCase):
    def test_example_1(self):
        self.assertEqual(max_profit([7,1,5,3,6,4]), 5)

    def test_no_profit(self):
        self.assertEqual(max_profit([7,6,4,3,1]), 0)

    def test_single_element(self):
        self.assertEqual(max_profit([1]), 0)
        
    def test_all_same(self):
        self.assertEqual(max_profit([5,5,5,5]), 0)

if __name__ == '__main__':
    unittest.main()
