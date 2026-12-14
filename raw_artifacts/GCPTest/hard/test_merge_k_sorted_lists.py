from merge_k_sorted_lists import ListNode, merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force

# Test for the class ListNode
def test_ListNode():
    node = ListNode(1)
    assert node.val == 1
    assert node.next is None

# Test for merge_k_lists function
def test_merge_k_lists():
    # Helper function to create linked lists
    def create_list(nums):
        dummy = ListNode(0)
        current = dummy
        for num in nums:
            current.next = ListNode(num)
            current = current.next
        return dummy.next
    
    # Helper function to convert linked list to list
    def to_list(head):
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    # Test example 1
    lists = [
        create_list([1, 4, 5]),
        create_list([1, 3, 4]),
        create_list([2, 6])
    ]
    merged_list = merge_k_lists(lists)
    assert to_list(merged_list) == [1, 1, 2, 3, 4, 4, 5, 6]

# Test for merge_k_lists_heap function
def test_merge_k_lists_heap():
    def create_list(nums):
        dummy = ListNode(0)
        current = dummy
        for num in nums:
            current.next = ListNode(num)
            current = current.next
        return dummy.next
    
    def to_list(head):
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    lists = [
        create_list([1, 4, 5]),
        create_list([1, 3, 4]),
        create_list([2, 6])
    ]
    merged_list = merge_k_lists_heap(lists)
    assert to_list(merged_list) == [1, 1, 2, 3, 4, 4, 5, 6]

# Test for merge_k_lists_iterative function
def test_merge_k_lists_iterative():
    def create_list(nums):
        dummy = ListNode(0)
        current = dummy
        for num in nums:
            current.next = ListNode(num)
            current = current.next
        return dummy.next
    
    def to_list(head):
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    lists = [
        create_list([1, 4, 5]),
        create_list([1, 3, 4]),
        create_list([2, 6])
    ]
    merged_list = merge_k_lists_iterative(lists)
    assert to_list(merged_list) == [1, 1, 2, 3, 4, 4, 5, 6]

# Test for merge_k_lists_brute_force function
def test_merge_k_lists_brute_force():
    def create_list(nums):
        dummy = ListNode(0)
        current = dummy
        for num in nums:
            current.next = ListNode(num)
            current = current.next
        return dummy.next
    
    def to_list(head):
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    lists = [
        create_list([1, 4, 5]),
        create_list([1, 3, 4]),
        create_list([2, 6])
    ]
    merged_list = merge_k_lists_brute_force(lists)
    assert to_list(merged_list) == [1, 1, 2, 3, 4, 4, 5, 6]

# Test edge cases
def test_empty_list():
    # Test with empty input
    assert merge_k_lists([]) is None
    assert merge_k_lists_heap([]) is None
    assert merge_k_lists_iterative([]) is None
    assert merge_k_lists_brute_force([]) is None

def test_single_list():
    def create_list(nums):
        dummy = ListNode(0)
        current = dummy
        for num in nums:
            current.next = ListNode(num)
            current = current.next
        return dummy.next
    
    def to_list(head):
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    lists = [create_list([1, 2, 3])]
    
    result1 = merge_k_lists(lists)
    result2 = merge_k_lists_heap(lists)
    result3 = merge_k_lists_iterative(lists)
    result4 = merge_k_lists_brute_force(lists)
    
    assert to_list(result1) == [1, 2, 3]
    assert to_list(result2) == [1, 2, 3]
    assert to_list(result3) == [1, 2, 3]
    assert to_list(result4) == [1, 2, 3]