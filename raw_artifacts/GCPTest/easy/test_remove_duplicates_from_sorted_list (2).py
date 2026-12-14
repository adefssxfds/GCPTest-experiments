from remove_duplicates_from_sorted_list import ListNode, delete_duplicates, delete_duplicates_recursive, list_to_array, array_to_list

def test_delete_duplicates():
    # Test case 1
    head = array_to_list([1, 1, 2])
    result = delete_duplicates(head)
    expected = [1, 2]
    assert list_to_array(result) == expected

    # Test case 2
    head = array_to_list([1, 1, 2, 3, 3])
    result = delete_duplicates(head)
    expected = [1, 2, 3]
    assert list_to_array(result) == expected

    # Test case 3
    head = array_to_list([])
    result = delete_duplicates(head)
    expected = []
    assert list_to_array(result) == expected

def test_delete_duplicates_recursive():
    # Test case 1
    head = array_to_list([1, 1, 2])
    result = delete_duplicates_recursive(head)
    expected = [1, 2]
    assert list_to_array(result) == expected

    # Test case 2
    head = array_to_list([1, 1, 2, 3, 3])
    result = delete_duplicates_recursive(head)
    expected = [1, 2, 3]
    assert list_to_array(result) == expected

    # Test case 3
    head = array_to_list([])
    result = delete_duplicates_recursive(head)
    expected = []
    assert list_to_array(result) == expected

def test_list_to_array():
    # Test case 1
    head = array_to_list([1, 2, 3])
    result = list_to_array(head)
    expected = [1, 2, 3]
    assert result == expected

    # Test case 2
    head = array_to_list([])
    result = list_to_array(head)
    expected = []
    assert result == expected

    # Test case 3
    head = array_to_list([1, 1, 2, 3, 3])
    result = list_to_array(head)
    expected = [1, 1, 2, 3, 3]
    assert result == expected

def test_array_to_list():
    # Test case 1
    arr = [1, 2, 3]
    result = array_to_list(arr)
    expected = array_to_list([1, 2, 3])
    assert list_to_array(result) == expected

    # Test case 2
    arr = []
    result = array_to_list(arr)
    expected = array_to_list([])
    assert list_to_array(result) == expected

    # Test case 3
    arr = [1, 1, 2, 3, 3]
    result = array_to_list(arr)
    expected = array_to_list([1, 1, 2, 3, 3])
    assert list_to_array(result) == expected

def test_ListNode():
    # Test case 1
    node = ListNode(1)
    assert node.val == 1
    assert node.next is None

    # Test case 2
    node1 = ListNode(1)
    node2 = ListNode(2)
    node1.next = node2
    assert node1.val == 1
    assert node1.next == node2
    assert node2.val == 2
    assert node2.next is None

    # Test case 3
    node1 = ListNode(1)
    node2 = ListNode(2)
    node3 = ListNode(3)
    node1.next = node2
    node2.next = node3
    assert node1.val == 1
    assert node1.next == node2
    assert node2.val == 2
    assert node2.next == node3
    assert node3.val == 3
    assert node3.next is None