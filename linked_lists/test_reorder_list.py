import unittest
from utils import ListNode
from reorder_list import reorder_list

def list_to_arr(head):
    arr = []
    while head:
        arr.append(head.val)
        head = head.next
    return arr

def arr_to_list(arr):
    if not arr: return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

class TestReorderList(unittest.TestCase):
    def test_even_nodes(self):
        head = arr_to_list([1,2,3,4])
        reorder_list(head)
        self.assertEqual(list_to_arr(head), [1,4,2,3])

    def test_odd_nodes(self):
        head = arr_to_list([1,2,3,4,5])
        reorder_list(head)
        self.assertEqual(list_to_arr(head), [1,5,2,4,3])

    def test_two_nodes(self):
        head = arr_to_list([1,2])
        reorder_list(head)
        self.assertEqual(list_to_arr(head), [1,2])

    def test_one_node(self):
        head = arr_to_list([1])
        reorder_list(head)
        self.assertEqual(list_to_arr(head), [1])

if __name__ == '__main__':
    unittest.main()
