import unittest
import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    if not lists:
        return None

    def merge_two_lists(
        l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next

        current.next = l1 if l1 else l2
        return dummy.next

    def merge_helper(start: int, end: int) -> Optional[ListNode]:
        if start == end:
            return lists[start]
        if start > end:
            return None

        mid = (start + end) // 2
        left = merge_helper(start, mid)
        right = merge_helper(mid + 1, end)

        return merge_two_lists(left, right)

    return merge_helper(0, len(lists) - 1)


def merge_k_lists_heap(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    if not lists:
        return None
    heap = []
    for i, head in enumerate(lists):
        if head:
            heapq.heappush(heap, (head.val, i, head))

    dummy = ListNode(0)
    current = dummy

    while heap:
        val, list_idx, node = heapq.heappop(heap)
        current.next = node
        current = current.next
        if node.next:
            heapq.heappush(heap, (node.next.val, list_idx, node.next))

    return dummy.next


def merge_k_lists_iterative(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    if not lists:
        return None

    def merge_two(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next

        current.next = l1 or l2
        return dummy.next

    while len(lists) > 1:
        merged_lists = []
        for i in range(0, len(lists), 2):
            l1 = lists[i]
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged_lists.append(merge_two(l1, l2))

        lists = merged_lists

    return lists[0] if lists else None


def merge_k_lists_brute_force(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    values = []

    for head in lists:
        current = head
        while current:
            values.append(current.val)
            current = current.next

    values.sort()
    dummy = ListNode(0)
    current = dummy

    for val in values:
        current.next = ListNode(val)
        current = current.next

    return dummy.next


# Helper functions for testing
def create_linked_list(values: List[int]) -> Optional[ListNode]:
    if not values:
        return None
    dummy = ListNode(0)
    current = dummy
    for val in values:
        current.next = ListNode(val)
        current = current.next
    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


class TestMergeKLists(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        lists = [
            create_linked_list([1, 4, 5]),
            create_linked_list([1, 3, 4]),
            create_linked_list([2, 6]),
        ]
        expected = [1, 1, 2, 3, 4, 4, 5, 6]

        # 测试所有实现
        result1 = linked_list_to_list(merge_k_lists(lists))
        result2 = linked_list_to_list(merge_k_lists_heap(lists))
        result3 = linked_list_to_list(merge_k_lists_iterative(lists))
        result4 = linked_list_to_list(merge_k_lists_brute_force(lists))

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)
        self.assertEqual(result4, expected)

    def test_example2(self):
        """测试空列表"""
        lists = []
        expected = []

        result1 = linked_list_to_list(merge_k_lists(lists))
        result2 = linked_list_to_list(merge_k_lists_heap(lists))
        result3 = linked_list_to_list(merge_k_lists_iterative(lists))
        result4 = linked_list_to_list(merge_k_lists_brute_force(lists))

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)
        self.assertEqual(result4, expected)

    def test_example3(self):
        """测试包含空链表的列表"""
        lists = [None]
        expected = []

        result1 = linked_list_to_list(merge_k_lists(lists))
        result2 = linked_list_to_list(merge_k_lists_heap(lists))
        result3 = linked_list_to_list(merge_k_lists_iterative(lists))
        result4 = linked_list_to_list(merge_k_lists_brute_force(lists))

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)
        self.assertEqual(result4, expected)

    def test_single_list(self):
        """测试单个链表"""
        lists = [create_linked_list([1, 2, 3, 4, 5])]
        expected = [1, 2, 3, 4, 5]

        result1 = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result1, expected)

    def test_two_empty_lists(self):
        """测试两个空链表"""
        lists = [None, None]
        expected = []

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_lists_with_duplicates(self):
        """测试包含重复元素的链表"""
        lists = [
            create_linked_list([1, 1, 2]),
            create_linked_list([1, 2, 2]),
            create_linked_list([2, 3, 3]),
        ]
        expected = [1, 1, 1, 2, 2, 2, 2, 3, 3]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_negative_numbers(self):
        """测试负数"""
        lists = [
            create_linked_list([-5, -3, 0]),
            create_linked_list([-4, -2, 1]),
            create_linked_list([-6, -1, 2]),
        ]
        expected = [-6, -5, -4, -3, -2, -1, 0, 1, 2]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_unequal_lengths(self):
        """测试不同长度的链表"""
        lists = [
            create_linked_list([1, 2, 3, 4, 5]),
            create_linked_list([6, 7]),
            create_linked_list([8, 9, 10]),
        ]
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_single_element_lists(self):
        """测试单元素链表"""
        lists = [
            create_linked_list([5]),
            create_linked_list([3]),
            create_linked_list([7]),
            create_linked_list([1]),
        ]
        expected = [1, 3, 5, 7]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_all_lists_empty(self):
        """测试所有链表为空"""
        lists = [None, None, None]
        expected = []

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_mixed_empty_and_non_empty(self):
        """测试混合空链表和非空链表"""
        lists = [
            None,
            create_linked_list([1, 3, 5]),
            None,
            create_linked_list([2, 4, 6]),
            None,
        ]
        expected = [1, 2, 3, 4, 5, 6]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_large_numbers(self):
        """测试大数字"""
        lists = [
            create_linked_list([10000, 10001, 10002]),
            create_linked_list([9999, 10000, 10003]),
            create_linked_list([10000, 10000, 10000]),
        ]
        expected = [9999, 10000, 10000, 10000, 10000, 10001, 10002, 10003]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_all_same_values(self):
        """测试所有值相同"""
        lists = [
            create_linked_list([1, 1, 1]),
            create_linked_list([1, 1]),
            create_linked_list([1, 1, 1, 1]),
        ]
        expected = [1, 1, 1, 1, 1, 1, 1, 1, 1]

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_large_k(self):
        """测试大量链表"""
        lists = []
        for i in range(100):
            lists.append(create_linked_list([i]))

        expected = list(range(100))
        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_large_lists(self):
        """测试大链表"""
        lists = [
            create_linked_list(list(range(0, 100, 2))),
            create_linked_list(list(range(1, 100, 2))),
        ]
        expected = list(range(100))

        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_descending_order_not_allowed(self):
        """测试降序（虽然约束说升序，但为了完整性）"""
        lists = [
            create_linked_list([5, 4, 3]),  # 这违反了约束，但测试算法行为
            create_linked_list([2, 1]),
        ]
        # 算法仍会按输入顺序合并，不会重新排序
        result = linked_list_to_list(merge_k_lists(lists))
        # 结果可能不是完全有序的，取决于实现
        # 这里我们只测试不会崩溃
        self.assertIsNotNone(result)

    def test_very_large_merge(self):
        """测试大规模合并"""
        total_elements = 10000
        lists = []
        for i in range(10):
            lists.append(create_linked_list(list(range(i, total_elements, 10))))

        expected = list(range(total_elements))
        result = linked_list_to_list(merge_k_lists(lists))
        self.assertEqual(result, expected)

    def test_heap_implementation_vs_recursive(self):
        """测试堆实现和递归实现的一致性"""
        lists = [
            create_linked_list([1, 4, 7, 10]),
            create_linked_list([2, 5, 8, 11]),
            create_linked_list([3, 6, 9, 12]),
        ]

        result_recursive = linked_list_to_list(merge_k_lists(lists))
        result_heap = linked_list_to_list(merge_k_lists_heap(lists))
        result_iterative = linked_list_to_list(merge_k_lists_iterative(lists))
        result_bruteforce = linked_list_to_list(merge_k_lists_brute_force(lists))

        self.assertEqual(result_recursive, result_heap)
        self.assertEqual(result_recursive, result_iterative)
        self.assertEqual(result_recursive, result_bruteforce)


if __name__ == "__main__":
    unittest.main()
