from remove_nth_node_from_end import Solution

def create_linked_list(arr):
    """Helper function to create a linked list from a list of values."""
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for value in arr[1:]:
        current.next = ListNode(value)
        current = current.next
    return head

def list_to_linked_list(arr):
    """Convert a list to a linked list."""
    return create_linked_list(arr)

def linked_list_to_list(head):
    """Convert a linked list to a list."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

class ListNode:
    """ Definition for singly-linked list. """
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 测试代码
def test_removeNthFromEnd_example1():
    solution = Solution()
    head = list_to_linked_list([1, 2, 3, 4, 5])
    result = solution.removeNthFromEnd(head, 2)
    assert linked_list_to_list(result) == [1, 2, 3, 5]

def test_removeNthFromEnd_example2():
    solution = Solution()
    head = list_to_linked_list([1])
    result = solution.removeNthFromEnd(head, 1)
    assert linked_list_to_list(result) == []

def test_removeNthFromEnd_example3():
    solution = Solution()
    head = list_to_linked_list([1, 2])
    result = solution.removeNthFromEnd(head, 1)
    assert linked_list_to_list(result) == [1]

def test_removeNthFromEnd_singleNode():
    solution = Solution()
    head = list_to_linked_list([1])
    result = solution.removeNthFromEnd(head, 1)
    assert linked_list_to_list(result) == []

def test_removeNthFromEnd_headNode():
    solution = Solution()
    head = list_to_linked_list([1, 2, 3, 4, 5])
    result = solution.removeNthFromEnd(head, 5)
    assert linked_list_to_list(result) == [2, 3, 4, 5]

def test_removeNthFromEnd_endNode():
    solution = Solution()
    head = list_to_linked_list([1, 2, 3, 4, 5])
    result = solution.removeNthFromEnd(head, 1)
    assert linked_list_to_list(result) == [1, 2, 3, 4]

def test_removeNthFromEnd_middleNode():
    solution = Solution()
    # 创建测试链表
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    
    # 调用函数
    new_head = solution.removeNthFromEnd(head, 2)
    
    # 验证结果
    assert new_head.val == 1
    assert new_head.next.val == 2
    assert new_head.next.next.val == 3
    assert new_head.next.next.next.val == 5
    assert new_head.next.next.next.next is None

def test_removeNthFromEnd_two_nodes_remove_first():
    solution = Solution()
    head = list_to_linked_list([1, 2])
    result = solution.removeNthFromEnd(head, 2)
    assert linked_list_to_list(result) == [2]

def test_removeNthFromEnd_two_nodes_remove_second():
    solution = Solution()
    head = list_to_linked_list([1, 2])
    result = solution.removeNthFromEnd(head, 1)
    assert linked_list_to_list(result) == [1]