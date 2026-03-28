import unittest
from contains_duplicate import contains_duplicate

class TestContainsDuplicate(unittest.TestCase):
    def test_example_1(self):
        self.assertTrue(contains_duplicate([1,2,3,1]))

    def test_example_2(self):
        self.assertFalse(contains_duplicate([1,2,3,4]))

    def test_example_3(self):
        self.assertTrue(contains_duplicate([1,1,1,3,3,4,3,2,4,2]))

    def test_empty(self):
        self.assertFalse(contains_duplicate([]))

    def test_single_element(self):
        self.assertFalse(contains_duplicate([5]))

if __name__ == '__main__':
    unittest.main()
