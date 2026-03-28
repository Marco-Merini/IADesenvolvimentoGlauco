import unittest
from min_stack import MinStack

class TestMinStack(unittest.TestCase):
    def test_example_1(self):
        minStack = MinStack()
        minStack.push(-2)
        minStack.push(0)
        minStack.push(-3)
        self.assertEqual(minStack.getMin(), -3)
        minStack.pop()
        self.assertEqual(minStack.top(), 0)
        self.assertEqual(minStack.getMin(), -2)

    def test_single_element(self):
        minStack = MinStack()
        minStack.push(5)
        self.assertEqual(minStack.getMin(), 5)
        self.assertEqual(minStack.top(), 5)

    def test_empty_operations(self):
        minStack = MinStack()
        self.assertIsNone(minStack.pop())
        self.assertIsNone(minStack.top())
        self.assertIsNone(minStack.getMin())

if __name__ == '__main__':
    unittest.main()
