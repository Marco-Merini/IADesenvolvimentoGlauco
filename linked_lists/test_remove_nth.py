import unittest
from utils import ListNode
from remove_nth import remove_nth_from_end

def list_to_arr(head):
    arr = []
    while head:
        arr.append(head.val)
        head = head.next
    return arr

class TestRemoveNth(unittest.TestCase):
    def test_example_1(self):
        head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
        res = remove_nth_from_end(head, 2)
        self.assertEqual(list_to_arr(res), [1, 2, 3, 5])

    def test_remove_only_element(self):
        head = ListNode(1)
        res = remove_nth_from_end(head, 1)
        self.assertEqual(list_to_arr(res), [])

    def test_remove_first_element(self):
        head = ListNode(1, ListNode(2))
        res = remove_nth_from_end(head, 2)
        self.assertEqual(list_to_arr(res), [2])

    def test_remove_last_element(self):
        head = ListNode(1, ListNode(2, ListNode(3)))
        res = remove_nth_from_end(head, 1)
        self.assertEqual(list_to_arr(res), [1, 2])

if __name__ == '__main__':
    unittest.main()
