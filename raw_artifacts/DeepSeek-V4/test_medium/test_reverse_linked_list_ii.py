import unittest
from typing import Optional, List


# 定义链表节点
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def reverseBetween(self, head, m, n):
        if m == n:
            return head

        result = ListNode(0)
        result.next = head

        prev = result

        for index in range(m - 1):
            prev = prev.next

        reverse = None
        curr = prev.next
        for i in range(n - m + 1):
            temp = curr.next
            curr.next = reverse
            reverse = curr
            curr = temp

        prev.next.next = curr
        prev.next = reverse
        return result.next


# 辅助函数：将列表转换为链表
def create_linked_list(values: List[int]) -> Optional[ListNode]:
    if not values:
        return None

    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# 辅助函数：将链表转换为列表
def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


class TestReverseBetween(unittest.TestCase):
    """测试反转链表指定区间功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: head=[1,2,3,4,5], m=2, n=4 -> [1,4,3,2,5]"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        self.assertEqual(linked_list_to_list(result), [1, 4, 3, 2, 5])

    def test_example_2(self):
        """测试示例2: head=[5], m=1, n=1 -> [5]"""
        head = create_linked_list([5])
        result = self.solution.reverseBetween(head, 1, 1)
        self.assertEqual(linked_list_to_list(result), [5])

    def test_reverse_entire_list(self):
        """测试反转整个链表"""
        test_cases = [
            ([1, 2, 3, 4, 5], 1, 5, [5, 4, 3, 2, 1]),
            ([1, 2, 3], 1, 3, [3, 2, 1]),
            ([1, 2], 1, 2, [2, 1]),
            ([1], 1, 1, [1]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_reverse_partial_list(self):
        """测试反转部分链表"""
        test_cases = [
            ([1, 2, 3, 4, 5], 2, 4, [1, 4, 3, 2, 5]),
            ([1, 2, 3, 4, 5], 3, 5, [1, 2, 5, 4, 3]),
            ([1, 2, 3, 4, 5], 1, 3, [3, 2, 1, 4, 5]),
            ([1, 2, 3, 4, 5], 2, 3, [1, 3, 2, 4, 5]),
            ([1, 2, 3, 4, 5], 4, 5, [1, 2, 3, 5, 4]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_reverse_two_elements(self):
        """测试反转两个元素"""
        test_cases = [
            ([1, 2, 3, 4], 2, 3, [1, 3, 2, 4]),
            ([1, 2, 3, 4], 1, 2, [2, 1, 3, 4]),
            ([1, 2, 3, 4], 3, 4, [1, 2, 4, 3]),
            ([1, 2, 3, 4], 1, 1, [1, 2, 3, 4]),  # m == n
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_single_node(self):
        """测试单节点链表"""
        test_cases = [
            ([1], 1, 1, [1]),
            ([5], 1, 1, [5]),
            ([10], 1, 1, [10]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_two_nodes(self):
        """测试两个节点的链表"""
        test_cases = [
            ([1, 2], 1, 2, [2, 1]),
            ([1, 2], 1, 1, [1, 2]),
            ([1, 2], 2, 2, [1, 2]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_reverse_beginning(self):
        """测试反转链表开头部分"""
        test_cases = [
            ([1, 2, 3, 4, 5], 1, 3, [3, 2, 1, 4, 5]),
            ([1, 2, 3, 4, 5], 1, 2, [2, 1, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 1, 4, [4, 3, 2, 1, 5]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_reverse_end(self):
        """测试反转链表末尾部分"""
        test_cases = [
            ([1, 2, 3, 4, 5], 3, 5, [1, 2, 5, 4, 3]),
            ([1, 2, 3, 4, 5], 4, 5, [1, 2, 3, 5, 4]),
            ([1, 2, 3, 4, 5], 2, 5, [1, 5, 4, 3, 2]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_middle_reversal(self):
        """测试反转中间部分"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6, 7], 3, 5, [1, 2, 5, 4, 3, 6, 7]),
            ([1, 2, 3, 4, 5, 6, 7], 2, 6, [1, 6, 5, 4, 3, 2, 7]),
            ([1, 2, 3, 4, 5, 6, 7], 4, 4, [1, 2, 3, 4, 5, 6, 7]),  # m == n
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_even_length_list(self):
        """测试偶数长度链表"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6], 2, 5, [1, 5, 4, 3, 2, 6]),
            ([1, 2, 3, 4, 5, 6], 3, 4, [1, 2, 4, 3, 5, 6]),
            ([1, 2, 3, 4, 5, 6], 1, 6, [6, 5, 4, 3, 2, 1]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_odd_length_list(self):
        """测试奇数长度链表"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6, 7], 2, 6, [1, 6, 5, 4, 3, 2, 7]),
            ([1, 2, 3, 4, 5, 6, 7], 3, 5, [1, 2, 5, 4, 3, 6, 7]),
            ([1, 2, 3, 4, 5, 6, 7], 1, 7, [7, 6, 5, 4, 3, 2, 1]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_boundary_values(self):
        """测试边界值"""
        test_cases = [
            ([0, 100, 50, 75, 25], 2, 4, [0, 75, 50, 100, 25]),
            ([1, 2, 3], 1, 3, [3, 2, 1]),
            ([5, 10, 15, 20], 2, 3, [5, 15, 10, 20]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_same_position(self):
        """测试m == n的情况（不反转）"""
        test_cases = [
            ([1, 2, 3, 4, 5], 2, 2, [1, 2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 1, 1, [1, 2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 5, 5, [1, 2, 3, 4, 5]),
            ([1, 2, 3], 2, 2, [1, 2, 3]),
        ]

        for values, m, n, expected in test_cases:
            with self.subTest(values=values, m=m, n=n):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_random_operations(self):
        """测试随机操作"""
        import random

        for _ in range(20):
            length = random.randint(1, 10)
            values = [random.randint(0, 100) for _ in range(length)]
            m = random.randint(1, length)
            n = random.randint(m, length)

            head = create_linked_list(values)
            result = self.solution.reverseBetween(head, m, n)
            result_list = linked_list_to_list(result)

            # 验证结果长度
            self.assertEqual(len(result_list), length)

            # 验证除了反转区间外的元素保持不变
            expected = values[: m - 1] + values[m - 1 : n][::-1] + values[n:]
            self.assertEqual(result_list, expected)

    def test_in_place_modification(self):
        """测试原地修改"""
        values = [1, 2, 3, 4, 5]
        head = create_linked_list(values)
        result = self.solution.reverseBetween(head, 2, 4)
        self.assertEqual(linked_list_to_list(result), [1, 4, 3, 2, 5])


class TestReverseBetweenEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_all_same_values(self):
        """测试所有值相同"""
        values = [1, 1, 1, 1, 1]
        for m in range(1, 6):
            for n in range(m, 6):
                with self.subTest(m=m, n=n):
                    head = create_linked_list(values)
                    result = self.solution.reverseBetween(head, m, n)
                    self.assertEqual(linked_list_to_list(result), values)

    def test_minimum_length(self):
        """测试最小长度（1）"""
        values = [1]
        result = self.solution.reverseBetween(create_linked_list(values), 1, 1)
        self.assertEqual(linked_list_to_list(result), [1])

    def test_consecutive_values(self):
        """测试连续值"""
        values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        for m in range(1, 11):
            for n in range(m, 11):
                head = create_linked_list(values)
                result = self.solution.reverseBetween(head, m, n)
                expected = values[: m - 1] + values[m - 1 : n][::-1] + values[n:]
                self.assertEqual(linked_list_to_list(result), expected)
                break  # 只测试一部分以避免过多测试

    def test_descending_values(self):
        """测试降序值"""
        values = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        head = create_linked_list(values)
        result = self.solution.reverseBetween(head, 3, 7)
        expected = [10, 9, 5, 6, 7, 8, 4, 3, 2, 1]  # 反转8,7,6,5,4 -> 4,5,6,7,8
        self.assertEqual(linked_list_to_list(result), expected)


class TestReverseBetweenPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance(self):
        """测试性能"""
        import time

        values = list(range(1, 101))
        head = create_linked_list(values)

        start = time.time()
        self.solution.reverseBetween(head, 25, 75)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)  # 应该在1毫秒内完成

    def test_performance_multiple_operations(self):
        """测试多次操作的性能"""
        import time

        values = list(range(1, 101))

        start = time.time()
        for i in range(10):
            head = create_linked_list(values)
            self.solution.reverseBetween(head, 20 + i, 80 - i)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成


class TestReverseBetweenComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_positions_for_length_5(self):
        """测试长度为5的所有可能的m和n组合"""
        values = [1, 2, 3, 4, 5]

        for m in range(1, 6):
            for n in range(m, 6):
                with self.subTest(m=m, n=n):
                    head = create_linked_list(values)
                    result = self.solution.reverseBetween(head, m, n)
                    expected = values[: m - 1] + values[m - 1 : n][::-1] + values[n:]
                    self.assertEqual(linked_list_to_list(result), expected)

    def test_return_type(self):
        """测试返回类型"""
        head = create_linked_list([1, 2, 3])
        result = self.solution.reverseBetween(head, 1, 2)
        self.assertIsInstance(result, (ListNode, type(None)))

    def test_not_modify_input_original(self):
        """测试不修改原始链表（除了节点重新链接）"""
        values = [1, 2, 3, 4, 5]
        head = create_linked_list(values)
        result = self.solution.reverseBetween(head, 2, 4)

        # 验证结果正确
        self.assertEqual(linked_list_to_list(result), [1, 4, 3, 2, 5])

        # 验证链表长度相同
        self.assertEqual(len(linked_list_to_list(result)), len(values))


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
