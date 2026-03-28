import unittest
from maximum_subarray import max_subarray

class TestMaximumSubarray(unittest.TestCase):
    def test_example_1(self):
        self.assertEqual(max_subarray([-2,1,-3,4,-1,2,1,-5,4]), 6)

    def test_example_2(self):
        self.assertEqual(max_subarray([1]), 1)

    def test_example_3(self):
        self.assertEqual(max_subarray([5,4,-1,7,8]), 23)

    def test_all_negative(self):
        self.assertEqual(max_subarray([-3,-5,-2,-1]), -1)

if __name__ == '__main__':
    unittest.main()
