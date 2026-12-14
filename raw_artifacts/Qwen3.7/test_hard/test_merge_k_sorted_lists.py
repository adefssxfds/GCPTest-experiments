import unittest
from typing import List, Optional
import heapq


# ================= 你的源代码 =================
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 将你的四个算法实现原样保留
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


# ================= 辅助工具函数 =================
def list_to_linked_list(lst):
    """将 Python 列表转换为链表"""
    if not lst:
        return None
    dummy = ListNode(0)
    current = dummy
    for val in lst:
        current.next = ListNode(val)
        current = current.next
    return dummy.next


def linked_list_to_list(head):
    """将链表转换为 Python 列表（方便断言）"""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ================= 单元测试类 =================
class TestMergeKLists(unittest.TestCase):
    def setUp(self):
        # 注册所有需要测试的算法
        self.algorithms = {
            "Divide & Conquer": merge_k_lists,
            "Min Heap": merge_k_lists_heap,
            "Iterative Merge": merge_k_lists_iterative,
            "Brute Force": merge_k_lists_brute_force,
        }

    def run_all_algorithms(self, input_lists, expected):
        """统一运行所有算法并验证结果"""
        for name, func in self.algorithms.items():
            with self.subTest(algorithm=name):
                # 每次测试前重新构建链表，防止链表被修改影响后续测试
                linked_lists = [list_to_linked_list(lst) for lst in input_lists]
                result_head = func(linked_lists)
                result_list = linked_list_to_list(result_head)
                self.assertEqual(result_list, expected, f"Algorithm [{name}] failed")

    def test_example_1(self):
        """测试示例 1: [[1,4,5],[1,3,4],[2,6]]"""
        input_lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        self.run_all_algorithms(input_lists, expected)

    def test_example_2(self):
        """测试示例 2: 空列表 []"""
        input_lists = []
        expected = []
        self.run_all_algorithms(input_lists, expected)

    def test_example_3(self):
        """测试示例 3: 包含一个空链表 [[]]"""
        input_lists = [[]]
        expected = []
        self.run_all_algorithms(input_lists, expected)

    def test_mixed_empty_lists(self):
        """测试: 混合包含空链表和非空链表"""
        input_lists = [[], [1, 2, 3], [], [4, 5], []]
        expected = [1, 2, 3, 4, 5]
        self.run_all_algorithms(input_lists, expected)

    def test_single_element_lists(self):
        """测试: 所有链表都只有一个元素"""
        input_lists = [[5], [2], [8], [1]]
        expected = [1, 2, 5, 8]
        self.run_all_algorithms(input_lists, expected)

    def test_negative_numbers(self):
        """测试: 包含负数"""
        input_lists = [[-3, -1, 0], [-2, 4], [-5]]
        expected = [-5, -3, -2, -1, 0, 4]
        self.run_all_algorithms(input_lists, expected)

    def test_identical_lists(self):
        """测试: 完全相同的链表"""
        input_lists = [[1, 2, 3], [1, 2, 3]]
        expected = [1, 1, 2, 2, 3, 3]
        self.run_all_algorithms(input_lists, expected)


if __name__ == "__main__":
    unittest.main()
