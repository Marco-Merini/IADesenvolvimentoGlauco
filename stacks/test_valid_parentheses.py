import unittest
from valid_parentheses import is_valid

class TestValidParentheses(unittest.TestCase):
    def test_example_1(self):
        self.assertTrue(is_valid("()"))

    def test_example_2(self):
        self.assertTrue(is_valid("()[]{}"))

    def test_example_3(self):
        self.assertFalse(is_valid("(]"))

    def test_nested(self):
        self.assertTrue(is_valid("({[]})"))

    def test_incomplete(self):
        self.assertFalse(is_valid("{["))
        self.assertFalse(is_valid("]"))

if __name__ == '__main__':
    unittest.main()
