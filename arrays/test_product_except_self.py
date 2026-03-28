import unittest
from product_except_self import product_except_self

class TestProductExceptSelf(unittest.TestCase):
    def test_example_1(self):
        self.assertEqual(product_except_self([1,2,3,4]), [24,12,8,6])

    def test_with_zero(self):
        self.assertEqual(product_except_self([-1,1,0,-3,3]), [0,0,9,0,0])

    def test_two_elements(self):
        self.assertEqual(product_except_self([0, 0]), [0, 0])

    def test_all_ones(self):
        self.assertEqual(product_except_self([1, 1, 1]), [1, 1, 1])

if __name__ == '__main__':
    unittest.main()
