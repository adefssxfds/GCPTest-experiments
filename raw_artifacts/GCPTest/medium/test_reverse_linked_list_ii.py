from reverse_linked_list_ii import ListNode, Solution

# Test for the ListNode class
def test_ListNode():
    # Test __init__()
    node = ListNode(1)
    assert node.val == 1
    assert node.next is None

# Test for the Solution class
def test_Solution_reverseBetween():
    # Test case 1: m = 1, n = 1, should not reverse
    s = Solution()
    head = ListNode(1)
    new_head = s.reverseBetween(head, 1, 1)
    assert new_head.val == 1
    assert new_head.next is None

    # Test case 2: m = 2, n = 2, should reverse only the second node
    head = ListNode(1)
    head.next = ListNode(2)
    new_head = s.reverseBetween(head, 2, 2)
    assert new_head.val == 1
    assert new_head.next.val == 2
    assert new_head.next.next is None

    # Test case 3: m = 1, n = 3, should reverse the first three nodes
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    new_head = s.reverseBetween(head, 1, 3)
    assert new_head.val == 3
    assert new_head.next.val == 2
    assert new_head.next.next.val == 1
    assert new_head.next.next.next.val == 4