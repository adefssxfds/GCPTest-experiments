from reverse_nodes_in_k_group import ListNode, Solution

# Test the ListNode class
def test_ListNode():
    # Test __init__()
    node = ListNode(1)
    assert node.val == 1
    assert node.next is None

# Test the reverseKGroup function
def test_reverseKGroup_empty_list():
    solution = Solution()
    head = None
    k = 1
    assert solution.reverseKGroup(head, k) is None

def test_reverseKGroup_single_node():
    solution = Solution()
    head = ListNode(1)
    k = 1
    new_head = solution.reverseKGroup(head, k)
    assert new_head.val == 1
    assert new_head.next is None

def test_reverseKGroup_even_k():
    solution = Solution()
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    k = 2
    new_head = solution.reverseKGroup(head, k)
    assert new_head.val == 2
    assert new_head.next.val == 1
    assert new_head.next.next.val == 4
    assert new_head.next.next.next.val == 3
    assert new_head.next.next.next.next.val == 5

def test_reverseKGroup_odd_k():
    solution = Solution()
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    k = 3
    new_head = solution.reverseKGroup(head, k)
    assert new_head.val == 3
    assert new_head.next.val == 2
    assert new_head.next.next.val == 1
    assert new_head.next.next.next.val == 4