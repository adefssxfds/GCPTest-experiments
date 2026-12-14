import unittest
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def delete_duplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    """迭代法"""
    if not head:
        return None
    
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    
    return head


def delete_duplicates_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """递归法"""
    if not head or not head.next:
        return head
    head.next = delete_duplicates_recursive(head.next)
    if head.val == head.next.val:
        return head.next
    
    return head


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


class TestDeleteDuplicates(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入数组, 期望输出数组)"""
        self.test_cases = [
            # (输入数组, 期望输出数组)
            ([1, 1, 2], [1, 2]),                    # 题目示例1
            ([1, 1, 2, 3, 3], [1, 2, 3]),           # 题目示例2
            ([], []),                                # 空链表
            ([1], [1]),                              # 单个节点
            ([1, 1, 1, 1], [1]),                     # 全部相同
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),     # 无重复
            ([1, 1, 1, 2, 2, 3], [1, 2, 3]),        # 多组重复
            ([-1, -1, 0, 0, 1, 1], [-1, 0, 1]),     # 包含负数
            ([1, 2, 2, 2, 3, 3, 4], [1, 2, 3, 4]),  # 多个连续重复
            ([1, 1, 2, 2, 3, 3, 4, 4], [1, 2, 3, 4]), # 全部成对重复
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
    
    def test_delete_duplicates_iterative(self):
        """测试 delete_duplicates（迭代法）"""
        self._run_test_for_method(delete_duplicates)
    
    def test_delete_duplicates_recursive(self):
        """测试 delete_duplicates_recursive（递归法）"""
        self._run_test_for_method(delete_duplicates_recursive)
    
    def test_all_methods_consistency(self):
        """验证两种方法对所有用例的输出结果完全一致"""
        for arr, expected in self.test_cases:
            with self.subTest(input=arr):
                head1 = array_to_list(arr)
                head2 = array_to_list(arr)
                result1 = list_to_array(delete_duplicates(head1))
                result2 = list_to_array(delete_duplicates_recursive(head2))
                self.assertEqual(result1, result2)
                self.assertEqual(result1, expected)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 空链表
        self.assertIsNone(delete_duplicates(None))
        self.assertIsNone(delete_duplicates_recursive(None))
        
        # 单个节点
        single_node = ListNode(5)
        result1 = delete_duplicates(single_node)
        self.assertIsNotNone(result1)
        self.assertEqual(result1.val, 5)
        self.assertIsNone(result1.next)
        
        single_node2 = ListNode(5)
        result2 = delete_duplicates_recursive(single_node2)
        self.assertIsNotNone(result2)
        self.assertEqual(result2.val, 5)
        self.assertIsNone(result2.next)
        
        # 最大长度300，全部相同
        arr_300_same = [0] * 300
        head1 = array_to_list(arr_300_same)
        head2 = array_to_list(arr_300_same)
        result1 = list_to_array(delete_duplicates(head1))
        result2 = list_to_array(delete_duplicates_recursive(head2))
        self.assertEqual(result1, [0])
        self.assertEqual(result2, [0])
        
        # 最大长度300，无重复
        arr_300_unique = list(range(300))
        head1 = array_to_list(arr_300_unique)
        head2 = array_to_list(arr_300_unique)
        result1 = list_to_array(delete_duplicates(head1))
        result2 = list_to_array(delete_duplicates_recursive(head2))
        self.assertEqual(result1, arr_300_unique)
        self.assertEqual(result2, arr_300_unique)


if __name__ == "__main__":
    unittest.main(verbosity=2)