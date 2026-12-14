import unittest
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    迭代法（双指针）
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    if not head:
        return None
    
    prev = None
    curr = head
    
    while curr:
        next_temp = curr.next
        curr.next = prev
        prev = curr
        curr = next_temp
    
    return prev


def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    递归法
    时间复杂度: O(n)
    空间复杂度: O(n) - 递归栈
    """
    if not head or not head.next:
        return head
    reversed_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None
    
    return reversed_head


def reverse_list_stack(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    栈方法
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    if not head:
        return None
    
    stack = []
    current = head
    while current:
        stack.append(current)
        current = current.next
    new_head = stack.pop()
    current = new_head
    
    while stack:
        current.next = stack.pop()
        current = current.next
    
    current.next = None
    return new_head


def list_to_array(head: Optional[ListNode]) -> list[int]:
    """链表转数组（辅助函数）"""
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


def array_to_list(arr: list[int]) -> Optional[ListNode]:
    """数组转链表（辅助函数）"""
    if not arr:
        return None
    
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    
    return head


class TestReverseList(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入数组, 期望输出数组)"""
        self.test_cases = [
            # (输入数组, 期望输出数组)
            ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),   # 题目示例1
            ([1, 2], [2, 1]),                      # 题目示例2
            ([], []),                               # 题目示例3 - 空链表
            ([1], [1]),                             # 单个节点
            ([1, 1, 1, 1], [1, 1, 1, 1]),           # 全部相同
            ([1, 2, 3], [3, 2, 1]),                 # 奇数长度
            ([1, 2, 3, 4], [4, 3, 2, 1]),           # 偶数长度
            ([-1, -2, -3, -4], [-4, -3, -2, -1]),   # 负数
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),     # 已降序，反转后升序
            ([1, 2, 2, 3, 3, 3], [3, 3, 3, 2, 2, 1]), # 有重复元素
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for arr, expected in self.test_cases:
            # 将数组转换为链表作为输入
            head = array_to_list(arr)
            with self.subTest(method=method.__name__, input=arr):
                result_head = method(head)
                result_arr = list_to_array(result_head)
                self.assertEqual(
                    result_arr, expected,
                    f"输入 {arr}，期望 {expected}，实际得到 {result_arr}"
                )
    
    def test_reverse_list_iterative(self):
        """测试 reverse_list（迭代法）"""
        self._run_test_for_method(reverse_list)
    
    def test_reverse_list_recursive(self):
        """测试 reverse_list_recursive（递归法）"""
        self._run_test_for_method(reverse_list_recursive)
    
    def test_reverse_list_stack(self):
        """测试 reverse_list_stack（栈方法）"""
        self._run_test_for_method(reverse_list_stack)
    
    def test_all_methods_consistency(self):
        """验证三种方法对所有用例的输出结果完全一致"""
        for arr, expected in self.test_cases:
            with self.subTest(input=arr):
                head1 = array_to_list(arr)
                head2 = array_to_list(arr)
                head3 = array_to_list(arr)
                result1 = list_to_array(reverse_list(head1))
                result2 = list_to_array(reverse_list_recursive(head2))
                result3 = list_to_array(reverse_list_stack(head3))
                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result1, expected)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 空链表
        self.assertIsNone(reverse_list(None))
        self.assertIsNone(reverse_list_recursive(None))
        self.assertIsNone(reverse_list_stack(None))
        
        # 单个节点
        single_node = ListNode(42)
        result1 = reverse_list(single_node)
        self.assertIsNotNone(result1)
        self.assertEqual(result1.val, 42)
        self.assertIsNone(result1.next)
        
        single_node2 = ListNode(42)
        result2 = reverse_list_recursive(single_node2)
        self.assertIsNotNone(result2)
        self.assertEqual(result2.val, 42)
        self.assertIsNone(result2.next)
        
        single_node3 = ListNode(42)
        result3 = reverse_list_stack(single_node3)
        self.assertIsNotNone(result3)
        self.assertEqual(result3.val, 42)
        self.assertIsNone(result3.next)
        
        # 两个节点
        head = ListNode(1, ListNode(2))
        result = reverse_list(head)
        self.assertEqual(result.val, 2)
        self.assertEqual(result.next.val, 1)
        self.assertIsNone(result.next.next)
        
        # 最大长度5000
        arr_5000 = list(range(5000))
        head1 = array_to_list(arr_5000)
        head2 = array_to_list(arr_5000)
        head3 = array_to_list(arr_5000)
        result1 = list_to_array(reverse_list(head1))
        result2 = list_to_array(reverse_list_recursive(head2))
        result3 = list_to_array(reverse_list_stack(head3))
        expected = list(range(4999, -1, -1))
        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)
        
        # 包含边界值 -5000 和 5000
        head = ListNode(-5000, ListNode(0, ListNode(5000)))
        result = reverse_list(head)
        self.assertEqual(list_to_array(result), [5000, 0, -5000])
    
    def test_reverse_twice_returns_original(self):
        """验证反转两次等于原链表"""
        test_arrays = [
            [1, 2, 3, 4, 5],
            [1, 2],
            [1],
            [1, 1, 2, 2, 3],
        ]
        
        for arr in test_arrays:
            with self.subTest(input=arr):
                # 第一次反转
                head = array_to_list(arr)
                reversed_once = reverse_list(head)
                # 第二次反转
                reversed_twice = reverse_list(reversed_once)
                # 应该等于原数组
                self.assertEqual(list_to_array(reversed_twice), arr)
    
    def test_recursive_stack_depth(self):
        """测试递归法在较长链表上的表现"""
        # 递归法在非常长的链表上可能会栈溢出
        # 这里测试一个适中的长度
        arr = list(range(1000))
        head = array_to_list(arr)
        result = reverse_list_recursive(head)
        expected = list(range(999, -1, -1))
        self.assertEqual(list_to_array(result), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)