import unittest


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def reverseBetween(self, head, m, n):
        """
        :type head: ListNode
        :type m: int
        :type n: int
        :rtype: ListNode
        """
        if m == n:
            return head

        result = ListNode(0)
        result.next = head

        prev = result

        for index in range(m-1):
            prev = prev.next

        reverse = None
        curr = prev.next
        for i in range(n-m+1):
            temp = curr.next
            curr.next = reverse
            reverse = curr
            curr = temp

        prev.next.next = curr
        prev.next = reverse
        return result.next


class LinkedListTestHelper:
    """链表测试辅助工具类"""

    @staticmethod
    def create_linked_list(arr):
        """根据数组创建链表，返回头节点"""
        if not arr:
            return None
        head = ListNode(arr[0])
        current = head
        for val in arr[1:]:
            current.next = ListNode(val)
            current = current.next
        return head

    @staticmethod
    def linked_list_to_array(head):
        """将链表转换为数组"""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result

    @staticmethod
    def print_linked_list(head):
        """打印链表（用于调试）"""
        arr = LinkedListTestHelper.linked_list_to_array(head)
        return " -> ".join(map(str, arr)) if arr else "Empty"


class TestReverseBetween(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()
        self.helper = LinkedListTestHelper()

    def assertReverseBetween(self, arr, m, n, expected_arr):
        """辅助方法：验证 reverseBetween 结果"""
        head = self.helper.create_linked_list(arr)
        result_head = self.solution.reverseBetween(head, m, n)
        result_arr = self.helper.linked_list_to_array(result_head)
        self.assertEqual(result_arr, expected_arr,
                        f"Input: {arr}, m={m}, n={n}, Expected: {expected_arr}, Got: {result_arr}")

    def test_example_1(self):
        """测试示例1: [1,2,3,4,5], m=2, n=4 -> [1,4,3,2,5]"""
        self.assertReverseBetween([1, 2, 3, 4, 5], 2, 4, [1, 4, 3, 2, 5])

    def test_example_2(self):
        """测试示例2: [5], m=1, n=1 -> [5] (m==n，不反转)"""
        self.assertReverseBetween([5], 1, 1, [5])

    def test_reverse_entire_list(self):
        """测试反转整个链表: [1,2,3,4,5], m=1, n=5 -> [5,4,3,2,1]"""
        self.assertReverseBetween([1, 2, 3, 4, 5], 1, 5, [5, 4, 3, 2, 1])

    def test_reverse_from_head(self):
        """测试从头部开始反转: [1,2,3,4,5], m=1, n=3 -> [3,2,1,4,5]"""
        self.assertReverseBetween([1, 2, 3, 4, 5], 1, 3, [3, 2, 1, 4, 5])

    def test_reverse_to_tail(self):
        """测试反转到尾部: [1,2,3,4,5], m=3, n=5 -> [1,2,5,4,3]"""
        self.assertReverseBetween([1, 2, 3, 4, 5], 3, 5, [1, 2, 5, 4, 3])

    def test_reverse_middle_section(self):
        """测试反转中间部分: [1,2,3,4,5,6], m=3, n=4 -> [1,2,4,3,5,6]"""
        self.assertReverseBetween([1, 2, 3, 4, 5, 6], 3, 4, [1, 2, 4, 3, 5, 6])

    def test_reverse_single_node(self):
        """测试反转单个节点: [1,2,3], m=2, n=2 -> [1,2,3] (无变化)"""
        self.assertReverseBetween([1, 2, 3], 2, 2, [1, 2, 3])

    def test_two_nodes_reverse_both(self):
        """测试两节点全部反转: [1,2], m=1, n=2 -> [2,1]"""
        self.assertReverseBetween([1, 2], 1, 2, [2, 1])

    def test_two_nodes_reverse_second(self):
        """测试两节点反转第二个: [1,2], m=2, n=2 -> [1,2]"""
        self.assertReverseBetween([1, 2], 2, 2, [1, 2])

    def test_with_negative_values(self):
        """测试包含负数: [-1,0,1,2,3], m=2, n=4 -> [-1,2,1,0,3]"""
        self.assertReverseBetween([-1, 0, 1, 2, 3], 2, 4, [-1, 2, 1, 0, 3])

    def test_with_duplicate_values(self):
        """测试包含重复值: [1,2,2,3,3], m=2, n=4 -> [1,3,2,2,3]"""
        self.assertReverseBetween([1, 2, 2, 3, 3], 2, 4, [1, 3, 2, 2, 3])

    def test_with_zero_values(self):
        """测试包含零值: [0,0,0,0], m=2, n=3 -> [0,0,0,0]"""
        self.assertReverseBetween([0, 0, 0, 0], 2, 3, [0, 0, 0, 0])

    def test_long_list_reverse_middle(self):
        """测试较长链表反转中间: [1,2,3,4,5,6,7,8], m=3, n=6 -> [1,2,6,5,4,3,7,8]"""
        self.assertReverseBetween([1, 2, 3, 4, 5, 6, 7, 8], 3, 6, [1, 2, 6, 5, 4, 3, 7, 8])

    def test_m_equals_1_n_equals_1(self):
        """测试 m=1, n=1: [1,2,3], m=1, n=1 -> [1,2,3]"""
        self.assertReverseBetween([1, 2, 3], 1, 1, [1, 2, 3])

    def test_m_equals_n_at_tail(self):
        """测试 m=n 在尾部: [1,2,3], m=3, n=3 -> [1,2,3]"""
        self.assertReverseBetween([1, 2, 3], 3, 3, [1, 2, 3])


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Reverse Linked List II 测试演示")
    print("=" * 60)

    solution = Solution()
    helper = LinkedListTestHelper()

    test_cases = [
        ([1, 2, 3, 4, 5], 2, 4),
        ([1, 2, 3, 4, 5], 1, 5),
        ([1, 2, 3, 4, 5], 1, 3),
        ([1, 2, 3, 4, 5], 3, 5),
        ([1, 2, 3], 2, 2),
        ([-1, 0, 1, 2, 3], 2, 4),
    ]

    for arr, m, n in test_cases:
        head = helper.create_linked_list(arr)
        print(f"原链表: {helper.print_linked_list(head)}")
        print(f"反转区间: m={m}, n={n}")
        result_head = solution.reverseBetween(head, m, n)
        print(f"结果:   {helper.print_linked_list(result_head)}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)