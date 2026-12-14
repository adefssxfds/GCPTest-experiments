from swap_nodes_in_pairs import ListNode, Solution

def test_ListNode():
    # Test __init__()
    node = ListNode(1)
    assert node.val == 1
    assert node.next is None

def test_Solution_swapPairs():
    # Test with empty list
    solution = Solution()
    head = None
    assert solution.swapPairs(head) is None

    # Test with one node
    head = ListNode(1)
    assert solution.swapPairs(head).val == 1
    assert solution.swapPairs(head).next is None

    # Test with two nodes
    head = ListNode(1)
    head.next = ListNode(2)
    head = solution.swapPairs(head)
    assert head.val == 2
    assert head.next.val == 1
    assert head.next.next is None

    # Test with three nodes
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head = solution.swapPairs(head)
    assert head.val == 2
    assert head.next.val == 1
    assert head.next.next.val == 3
    assert head.next.next.next is None

    # Test with four nodes
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head = solution.swapPairs(head)
    assert head.val == 2
    assert head.next.val == 1
    assert head.next.next.val == 4
    assert head.next.next.next.val == 3