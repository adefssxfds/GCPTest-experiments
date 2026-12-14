from reverse_linked_list import ListNode, reverse_list, reverse_list_recursive, reverse_list_stack

def create_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for value in values[1:]:
        current.next = ListNode(value)
        current = current.next
    return head

def to_list(node):
    values = []
    while node:
        values.append(node.val)
        node = node.next
    return values

def test_reverse_list():
    test_cases = [
        ([1,2,3,4,5], [5,4,3,2,1]),
        ([1,2], [2,1]),
        ([], []),
        ([1], [1])
    ]

    for input_list, expected_output in test_cases:
        head = create_list(input_list)
        result = to_list(reverse_list(head))
        assert result == expected_output

def test_reverse_list_recursive():
    test_cases = [
        ([1,2,3,4,5], [5,4,3,2,1]),
        ([1,2], [2,1]),
        ([], []),
        ([1], [1])
    ]

    for input_list, expected_output in test_cases:
        head = create_list(input_list)
        result = to_list(reverse_list_recursive(head))
        assert result == expected_output

def test_reverse_list_stack():
    test_cases = [
        ([1,2,3,4,5], [5,4,3,2,1]),
        ([1,2], [2,1]),
        ([], []),
        ([1], [1])
    ]

    for input_list, expected_output in test_cases:
        head = create_list(input_list)
        result = to_list(reverse_list_stack(head))
        assert result == expected_output

def test_ListNode():
    # Test the __init__ method
    node = ListNode(1)
    assert node.val == 1
    assert node.next is None

    # Test the __init__ method with next node
    node_next = ListNode(2)
    node = ListNode(1, node_next)
    assert node.val == 1
    assert node.next == node_next