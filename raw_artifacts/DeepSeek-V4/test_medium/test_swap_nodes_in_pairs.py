import unittest
from typing import Optional, List


# 定义链表节点
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def swapPairs(self, head):
        if head is None:
            return head

        ref = head

        while ref is not None and ref.next is not None:
            ref.val, ref.next.val = ref.next.val, ref.val
            ref = ref.next.next

        return head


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


class TestSwapPairs(unittest.TestCase):
    """测试两两交换链表节点功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: [1,2,3,4] -> [2,1,4,3]"""
        head = create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), [2, 1, 4, 3])

    def test_example_2(self):
        """测试示例2: [] -> []"""
        head = None
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), [])

    def test_example_3(self):
        """测试示例3: [1] -> [1]"""
        head = create_linked_list([1])
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), [1])

    def test_even_length(self):
        """测试偶数长度链表"""
        test_cases = [
            ([1, 2], [2, 1]),
            ([1, 2, 3, 4], [2, 1, 4, 3]),
            ([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5]),
            ([10, 20, 30, 40], [20, 10, 40, 30]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_odd_length(self):
        """测试奇数长度链表（最后一个元素不变）"""
        test_cases = [
            ([1], [1]),
            ([1, 2, 3], [2, 1, 3]),
            ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
            ([1, 2, 3, 4, 5, 6, 7], [2, 1, 4, 3, 6, 5, 7]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_single_element(self):
        """测试单节点链表"""
        test_cases = [
            ([1], [1]),
            ([5], [5]),
            ([10], [10]),
            ([-5], [-5]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_two_elements(self):
        """测试两个节点的链表"""
        test_cases = [
            ([1, 2], [2, 1]),
            ([3, 4], [4, 3]),
            ([-1, -2], [-2, -1]),
            ([0, 0], [0, 0]),
            ([100, 200], [200, 100]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_three_elements(self):
        """测试三个节点的链表"""
        test_cases = [
            ([1, 2, 3], [2, 1, 3]),
            ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
            ([10, 20, 30], [20, 10, 30]),
            ([-1, -2, -3], [-2, -1, -3]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_all_same_values(self):
        """测试所有值相同"""
        test_cases = [
            ([1, 1], [1, 1]),
            ([1, 1, 1], [1, 1, 1]),
            ([1, 1, 1, 1], [1, 1, 1, 1]),
            ([5, 5, 5, 5, 5], [5, 5, 5, 5, 5]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_negative_values(self):
        """测试负值"""
        test_cases = [
            ([-1, -2], [-2, -1]),
            ([-1, -2, -3], [-2, -1, -3]),
            ([-1, -2, -3, -4], [-2, -1, -4, -3]),
            ([-5, -10, -15, -20, -25], [-10, -5, -20, -15, -25]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_mixed_values(self):
        """测试混合值"""
        test_cases = [
            ([1, -2, 3, -4], [-2, 1, -4, 3]),
            ([0, 5, -5, 10], [5, 0, 10, -5]),
            ([-10, 20, -30, 40, -50], [20, -10, 40, -30, -50]),
        ]

        for values, expected in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = self.solution.swapPairs(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_boundary_values(self):
        """测试边界值（0 和 1000）"""
        values = [0, 1000]
        expected = [1000, 0]
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), expected)

    def test_large_list(self):
        """测试大链表"""
        values = list(range(1, 21))
        expected = []
        for i in range(0, len(values), 2):
            if i + 1 < len(values):
                expected.append(values[i + 1])
                expected.append(values[i])
            else:
                expected.append(values[i])

        head = create_linked_list(values)
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), expected)

    def test_in_place_modification(self):
        """测试原地修改（交换值）"""
        values = [1, 2, 3, 4]
        head = create_linked_list(values)
        original_id = id(head)
        result = self.solution.swapPairs(head)

        # 应该是同一个对象
        self.assertEqual(id(result), original_id)
        self.assertEqual(linked_list_to_list(result), [2, 1, 4, 3])

    def test_swap_twice(self):
        """测试两次交换回到原样"""
        values = [1, 2, 3, 4, 5]
        head = create_linked_list(values)

        # 第一次交换
        result1 = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result1), [2, 1, 4, 3, 5])

        # 第二次交换（应该回到原样）
        result2 = self.solution.swapPairs(result1)
        self.assertEqual(linked_list_to_list(result2), values)

    def test_random_operations(self):
        """测试随机操作"""
        import random

        for _ in range(20):
            length = random.randint(0, 10)
            values = [random.randint(-100, 100) for _ in range(length)]
            expected = []
            for i in range(0, len(values), 2):
                if i + 1 < len(values):
                    expected.append(values[i + 1])
                    expected.append(values[i])
                else:
                    expected.append(values[i])

            head = create_linked_list(values)
            result = self.solution.swapPairs(head)
            self.assertEqual(linked_list_to_list(result), expected)

    def test_preserve_structure(self):
        """测试保留链表结构（长度不变）"""
        values = [1, 2, 3, 4, 5]
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)

        # 计算链表长度
        def get_length(head):
            count = 0
            current = head
            while current:
                count += 1
                current = current.next
            return count

        self.assertEqual(get_length(result), len(values))


class TestSwapPairsEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_empty_list(self):
        """测试空链表"""
        result = self.solution.swapPairs(None)
        self.assertIsNone(result)

    def test_single_node(self):
        """测试单节点"""
        values = [1]
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), [1])

    def test_two_nodes_same_value(self):
        """测试两个节点相同值"""
        values = [5, 5]
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), [5, 5])

    def test_alternating_values(self):
        """测试交替值"""
        values = [1, 2, 1, 2, 1]
        expected = [2, 1, 2, 1, 1]  # 注意最后一个1保持不变
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), expected)

    def test_zeros_and_ones(self):
        """测试0和1混合"""
        values = [0, 1, 0, 1, 0]
        expected = [1, 0, 1, 0, 0]
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)
        self.assertEqual(linked_list_to_list(result), expected)


class TestSwapPairsPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_large_list(self):
        """测试大链表性能"""
        import time

        values = list(range(10000))
        head = create_linked_list(values)

        start = time.time()
        result = self.solution.swapPairs(head)
        elapsed = time.time() - start

        self.assertEqual(
            linked_list_to_list(result)[:10], [1, 0, 3, 2, 5, 4, 7, 6, 9, 8]
        )
        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成

    def test_performance_multiple_operations(self):
        """测试多次操作性能"""
        import time

        values = list(range(1000))

        start = time.time()
        for _ in range(100):
            head = create_linked_list(values)
            self.solution.swapPairs(head)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.1)  # 应该在100毫秒内完成


class TestSwapPairsComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_lengths_up_to_10(self):
        """测试所有长度1-10"""
        for length in range(1, 11):
            values = list(range(1, length + 1))
            expected = []
            for i in range(0, len(values), 2):
                if i + 1 < len(values):
                    expected.append(values[i + 1])
                    expected.append(values[i])
                else:
                    expected.append(values[i])

            head = create_linked_list(values)
            result = self.solution.swapPairs(head)
            with self.subTest(length=length):
                self.assertEqual(linked_list_to_list(result), expected)

    def test_return_type(self):
        """测试返回类型"""
        head = create_linked_list([1, 2])
        result = self.solution.swapPairs(head)
        self.assertIsInstance(result, (ListNode, type(None)))

    def test_not_break_list(self):
        """测试不破坏链表"""
        values = [1, 2, 3, 4]
        head = create_linked_list(values)
        result = self.solution.swapPairs(head)

        # 验证链表没有断裂
        current = result
        count = 0
        while current:
            count += 1
            current = current.next
        self.assertEqual(count, len(values))

    def test_swap_pairs_idempotent(self):
        """测试两次交换是幂等的（回到原样）"""
        values = [1, 2, 3, 4, 5, 6]
        head = create_linked_list(values)

        # 第一次交换
        result1 = self.solution.swapPairs(head)
        # 第二次交换
        result2 = self.solution.swapPairs(result1)

        self.assertEqual(linked_list_to_list(result2), values)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
