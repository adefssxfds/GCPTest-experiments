import unittest
from typing import Optional, List, Set


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


def has_cycle(head: Optional[ListNode]) -> bool:
    if not head or not head.next:
        return False

    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


def has_cycle_hash_set(head: Optional[ListNode]) -> bool:
    if not head:
        return False

    visited = set()
    current = head

    while current:
        if current in visited:
            return True
        visited.add(current)
        current = current.next

    return False


# 辅助函数：从列表创建链表
def create_linked_list(values: List[int], pos: int) -> Optional[ListNode]:
    """从值列表和环位置创建链表"""
    if not values:
        return None

    # 创建所有节点
    nodes = [ListNode(val) for val in values]

    # 连接节点
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    # 如果有环，连接尾部到指定位置
    if pos >= 0 and pos < len(nodes):
        nodes[-1].next = nodes[pos]

    return nodes[0] if nodes else None


def linked_list_to_list(head: Optional[ListNode], max_nodes: int = 20) -> List[int]:
    """将链表转换为值列表（用于调试，避免无限循环）"""
    result = []
    visited = set()
    current = head

    while current and len(result) < max_nodes and current not in visited:
        visited.add(current)
        result.append(current.val)
        current = current.next

    if current in visited and len(result) < max_nodes:
        result.append(current.val)

    return result


class TestLinkedListCycle(unittest.TestCase):
    """测试环形链表问题"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1: [3,2,0,-4], pos = 1
        head = create_linked_list([3, 2, 0, -4], 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

        # Example 2: [1,2], pos = 0
        head = create_linked_list([1, 2], 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

        # Example 3: [1], pos = -1
        head = create_linked_list([1], -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_empty_list(self):
        """测试空链表"""
        head = None
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_single_node_no_cycle(self):
        """测试单节点无环"""
        head = create_linked_list([1], -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_single_node_with_cycle(self):
        """测试单节点有环（自环）"""
        head = create_linked_list([1], 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_two_nodes_no_cycle(self):
        """测试两节点无环"""
        head = create_linked_list([1, 2], -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_two_nodes_with_cycle(self):
        """测试两节点有环"""
        # 尾部连接到第0个节点
        head = create_linked_list([1, 2], 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

        # 尾部连接到第1个节点（自环）
        head = create_linked_list([1, 2], 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_multiple_nodes_no_cycle(self):
        """测试多节点无环"""
        for n in [3, 5, 10, 20]:
            with self.subTest(n=n):
                values = list(range(n))
                head = create_linked_list(values, -1)
                self.assertFalse(has_cycle(head))
                self.assertFalse(has_cycle_hash_set(head))

    def test_cycle_at_beginning(self):
        """测试环在开始位置"""
        values = [1, 2, 3, 4, 5]

        # 尾部连接到第0个节点
        head = create_linked_list(values, 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_cycle_at_middle(self):
        """测试环在中间位置"""
        values = [1, 2, 3, 4, 5, 6, 7]

        for pos in range(1, len(values) - 1):
            with self.subTest(pos=pos):
                head = create_linked_list(values, pos)
                self.assertTrue(has_cycle(head))
                self.assertTrue(has_cycle_hash_set(head))

    def test_cycle_at_end(self):
        """测试环在结尾位置（自环）"""
        values = [1, 2, 3, 4, 5]

        # 尾部连接到最后一个节点（自环）
        head = create_linked_list(values, len(values) - 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_cycle_of_different_sizes(self):
        """测试不同大小的环"""
        for cycle_size in range(2, 10):
            total_nodes = cycle_size + 5
            values = list(range(total_nodes))

            # 在中间位置创建环
            pos = total_nodes - cycle_size
            head = create_linked_list(values, pos)

            self.assertTrue(has_cycle(head))
            self.assertTrue(has_cycle_hash_set(head))

    def test_negative_values(self):
        """测试负值"""
        values = [-3, -2, 0, -4, -5]
        head = create_linked_list(values, 2)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

        # 无环
        head = create_linked_list(values, -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_large_values(self):
        """测试大值"""
        values = [100000, -100000, 50000, -50000]
        head = create_linked_list(values, 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_all_positions_with_cycle(self):
        """测试所有可能的环位置"""
        values = [1, 2, 3, 4, 5]

        for pos in range(len(values)):
            with self.subTest(pos=pos):
                head = create_linked_list(values, pos)
                self.assertTrue(has_cycle(head))
                self.assertTrue(has_cycle_hash_set(head))

    def test_long_chain_no_cycle(self):
        """测试长链无环"""
        n = 1000
        values = list(range(n))
        head = create_linked_list(values, -1)

        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_cycle_with_single_node(self):
        """测试单节点环"""
        values = [42]
        head = create_linked_list(values, 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_consistency_between_methods(self):
        """测试两种方法的一致性"""
        test_cases = [
            ([], -1),
            ([1], -1),
            ([1], 0),
            ([1, 2], -1),
            ([1, 2], 0),
            ([1, 2], 1),
            ([1, 2, 3, 4, 5], -1),
            ([1, 2, 3, 4, 5], 0),
            ([1, 2, 3, 4, 5], 2),
            ([1, 2, 3, 4, 5], 4),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3),
        ]

        for values, pos in test_cases:
            with self.subTest(values=values, pos=pos):
                head = create_linked_list(values, pos)
                result1 = has_cycle(head)
                result2 = has_cycle_hash_set(head)
                self.assertEqual(result1, result2)

    def test_performance_comparison(self):
        """测试性能比较：快慢指针 vs 哈希表"""
        import time

        # 创建长链有环
        n = 10000
        values = list(range(n))
        head = create_linked_list(values, n // 2)

        # 测试快慢指针
        start = time.time()
        has_cycle(head)
        fast_time = time.time() - start

        # 测试哈希表
        start = time.time()
        has_cycle_hash_set(head)
        hash_time = time.time() - start

        # 两者都应该很快完成
        self.assertLess(fast_time, 0.01)
        self.assertLess(hash_time, 0.01)

        # 快慢指针通常更快（使用更少内存）
        # 但哈希表也可能很快，所以这里只验证两者都正确
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_no_cycle_with_duplicate_values(self):
        """测试重复值但无环"""
        values = [1, 2, 1, 2, 3]
        head = create_linked_list(values, -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

    def test_cycle_with_duplicate_values(self):
        """测试重复值且有环"""
        values = [1, 2, 1, 2, 3]
        head = create_linked_list(values, 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_max_constraints(self):
        """测试最大约束：10^4个节点"""
        n = 10000
        values = list(range(n))

        # 无环
        head = create_linked_list(values, -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))

        # 有环（在中间）
        head = create_linked_list(values, 5000)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

        # 有环（在开头）
        head = create_linked_list(values, 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_large_cycle_detection(self):
        """测试检测大环"""
        n = 5000
        values = list(range(n))

        # 尾部连接到第1000个节点
        head = create_linked_list(values, 1000)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

        # 尾部连接到最后一个节点（自环）
        head = create_linked_list(values, n - 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_small_cycle_detection(self):
        """测试检测小环"""
        n = 10
        values = list(range(n))

        # 尾部连接到第8个节点（小环）
        head = create_linked_list(values, 8)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))

    def test_memory_usage(self):
        """测试哈希表方法的内存使用"""
        import sys

        n = 1000
        values = list(range(n))
        head = create_linked_list(values, 500)

        # 快慢指针使用O(1)内存
        # 哈希表使用O(n)内存
        # 这里只测试哈希表方法可以处理
        self.assertTrue(has_cycle_hash_set(head))

    def test_cycle_position_validation(self):
        """测试环位置验证"""
        values = [1, 2, 3, 4, 5]

        # pos = -1: 无环
        head = create_linked_list(values, -1)
        self.assertFalse(has_cycle(head))

        # pos = 0: 环在开头
        head = create_linked_list(values, 0)
        self.assertTrue(has_cycle(head))

        # pos = 2: 环在中间
        head = create_linked_list(values, 2)
        self.assertTrue(has_cycle(head))

        # pos = 4: 环在结尾
        head = create_linked_list(values, 4)
        self.assertTrue(has_cycle(head))


class TestHelperFunctions(unittest.TestCase):
    """测试辅助函数"""

    def test_create_linked_list(self):
        """测试创建链表函数"""
        # 空列表
        head = create_linked_list([], -1)
        self.assertIsNone(head)

        # 单节点
        head = create_linked_list([1], -1)
        self.assertEqual(head.val, 1)
        self.assertIsNone(head.next)

        # 多节点
        values = [1, 2, 3]
        head = create_linked_list(values, -1)
        self.assertEqual(head.val, 1)
        self.assertEqual(head.next.val, 2)
        self.assertEqual(head.next.next.val, 3)
        self.assertIsNone(head.next.next.next)

    def test_linked_list_to_list(self):
        """测试链表转列表函数"""
        # 无环
        values = [1, 2, 3, 4]
        head = create_linked_list(values, -1)
        result = linked_list_to_list(head)
        self.assertEqual(result[: len(values)], values)

        # 有环（限制输出以避免无限循环）
        head = create_linked_list(values, 1)
        result = linked_list_to_list(head, max_nodes=10)
        self.assertEqual(result[:4], values)
        self.assertEqual(result[4], 2)  # 环回到第二个节点


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
