import unittest
from utils import ListNode
from reverse_list import reverse_list

def list_to_arr(head):
    arr = []
    while head:
        arr.append(head.val)
        head = head.next
    return arr

class TestReverseList(unittest.TestCase):
    def test_example_1(self):
        head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
        res = reverse_list(head)
        self.assertEqual(list_to_arr(res), [5, 4, 3, 2, 1])

    def test_example_2(self):
        head = ListNode(1, ListNode(2))
        res = reverse_list(head)
        self.assertEqual(list_to_arr(res), [2, 1])

    def test_empty(self):
        res = reverse_list(None)
        self.assertEqual(list_to_arr(res), [])
        
    def test_single_element(self):
        head = ListNode(7)
        res = reverse_list(head)
        self.assertEqual(list_to_arr(res), [7])

if __name__ == '__main__':
    unittest.main()
