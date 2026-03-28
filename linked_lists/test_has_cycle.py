import unittest
from utils import ListNode
from has_cycle import has_cycle

class TestHasCycle(unittest.TestCase):
    def test_cycle_exists(self):
        n1 = ListNode(3)
        n2 = ListNode(2)
        n3 = ListNode(0)
        n4 = ListNode(-4)
        n1.next = n2
        n2.next = n3
        n3.next = n4
        n4.next = n2 # Cycle
        self.assertTrue(has_cycle(n1))

    def test_no_cycle(self):
        n1 = ListNode(1)
        n2 = ListNode(2)
        n1.next = n2
        self.assertFalse(has_cycle(n1))

    def test_single_element_no_cycle(self):
        self.assertFalse(has_cycle(ListNode(1)))

    def test_empty_list(self):
        self.assertFalse(has_cycle(None))

if __name__ == '__main__':
    unittest.main()
