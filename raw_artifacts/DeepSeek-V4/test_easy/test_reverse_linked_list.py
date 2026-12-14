import unittest
from typing import Optional, List


# ListNode 定义
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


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


# 辅助函数：将链表转换为列表（用于测试验证）
def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


# 这里复制您提供的所有实现函数
def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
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
    if not head or not head.next:
        return head
    reversed_head = reverse_list_recursive(head.next)
    head.next.next = head
    head.next = None

    return reversed_head


def reverse_list_stack(head: Optional[ListNode]) -> Optional[ListNode]:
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


class TestReverseLinkedList(unittest.TestCase):
    """测试反转链表功能"""

    def test_example_1(self):
        """测试示例1: [1,2,3,4,5] -> [5,4,3,2,1]"""
        head = create_linked_list([1, 2, 3, 4, 5])

        # 测试迭代实现
        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), [5, 4, 3, 2, 1])

        # 测试递归实现
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_recursive(head)
        self.assertEqual(linked_list_to_list(result), [5, 4, 3, 2, 1])

        # 测试栈实现
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_stack(head)
        self.assertEqual(linked_list_to_list(result), [5, 4, 3, 2, 1])

    def test_example_2(self):
        """测试示例2: [1,2] -> [2,1]"""
        head = create_linked_list([1, 2])

        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), [2, 1])

        head = create_linked_list([1, 2])
        result = reverse_list_recursive(head)
        self.assertEqual(linked_list_to_list(result), [2, 1])

        head = create_linked_list([1, 2])
        result = reverse_list_stack(head)
        self.assertEqual(linked_list_to_list(result), [2, 1])

    def test_example_3(self):
        """测试示例3: [] -> []"""
        head = create_linked_list([])

        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), [])

        result = reverse_list_recursive(head)
        self.assertEqual(linked_list_to_list(result), [])

        result = reverse_list_stack(head)
        self.assertEqual(linked_list_to_list(result), [])

    def test_single_node(self):
        """测试单个节点: [1] -> [1]"""
        head = create_linked_list([1])

        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), [1])

        head = create_linked_list([1])
        result = reverse_list_recursive(head)
        self.assertEqual(linked_list_to_list(result), [1])

        head = create_linked_list([1])
        result = reverse_list_stack(head)
        self.assertEqual(linked_list_to_list(result), [1])

    def test_two_nodes(self):
        """测试两个节点: [1,2] -> [2,1]"""
        head = create_linked_list([1, 2])

        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), [2, 1])

        head = create_linked_list([1, 2])
        result = reverse_list_recursive(head)
        self.assertEqual(linked_list_to_list(result), [2, 1])

        head = create_linked_list([1, 2])
        result = reverse_list_stack(head)
        self.assertEqual(linked_list_to_list(result), [2, 1])

    def test_even_length(self):
        """测试偶数长度链表"""
        test_cases = [
            ([1, 2, 3, 4], [4, 3, 2, 1]),
            ([1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1]),
            ([10, 20, 30, 40], [40, 30, 20, 10]),
        ]

        for original, expected in test_cases:
            with self.subTest(original=original):
                head = create_linked_list(original)
                result = reverse_list(head)
                self.assertEqual(linked_list_to_list(result), expected)

                head = create_linked_list(original)
                result = reverse_list_recursive(head)
                self.assertEqual(linked_list_to_list(result), expected)

                head = create_linked_list(original)
                result = reverse_list_stack(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_odd_length(self):
        """测试奇数长度链表"""
        test_cases = [
            ([1, 2, 3], [3, 2, 1]),
            ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
            ([10, 20, 30, 40, 50], [50, 40, 30, 20, 10]),
        ]

        for original, expected in test_cases:
            with self.subTest(original=original):
                head = create_linked_list(original)
                result = reverse_list(head)
                self.assertEqual(linked_list_to_list(result), expected)

                head = create_linked_list(original)
                result = reverse_list_recursive(head)
                self.assertEqual(linked_list_to_list(result), expected)

                head = create_linked_list(original)
                result = reverse_list_stack(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_large_list(self):
        """测试大列表（边界值）"""
        # 5000个节点
        original = list(range(5000))
        expected = list(range(4999, -1, -1))

        head = create_linked_list(original)
        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), expected)

        # 测试负值
        original = list(range(-2500, 2500))
        expected = list(range(2499, -2501, -1))

        head = create_linked_list(original)
        result = reverse_list(head)
        self.assertEqual(linked_list_to_list(result), expected)

    def test_negative_values(self):
        """测试负值节点"""
        test_cases = [
            ([-1, -2, -3], [-3, -2, -1]),
            ([5, -3, 7, -9, 2], [2, -9, 7, -3, 5]),
            ([-5000, 5000, -2500, 2500], [2500, -2500, 5000, -5000]),
        ]

        for original, expected in test_cases:
            with self.subTest(original=original):
                head = create_linked_list(original)
                result = reverse_list(head)
                self.assertEqual(linked_list_to_list(result), expected)

                head = create_linked_list(original)
                result = reverse_list_recursive(head)
                self.assertEqual(linked_list_to_list(result), expected)

                head = create_linked_list(original)
                result = reverse_list_stack(head)
                self.assertEqual(linked_list_to_list(result), expected)

    def test_all_implementations_consistent(self):
        """测试所有实现对于随机列表的一致性"""
        import random

        test_cases = [
            [1, 2, 3, 4, 5],
            [1, 2],
            [1],
            [],
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            [5, 4, 3, 2, 1],
            [10, 20, 30, 40, 50],
            [-1, -2, -3, -4, -5],
            [0, 0, 0, 0, 0],
            [100, -100, 200, -200, 300],
        ]

        # 添加一些随机测试用例
        for _ in range(5):
            length = random.randint(1, 20)
            random_list = [random.randint(-5000, 5000) for _ in range(length)]
            test_cases.append(random_list)

        for original in test_cases:
            with self.subTest(original=original):
                # 迭代实现
                head = create_linked_list(original)
                result_iter = reverse_list(head)
                result_iter_list = linked_list_to_list(result_iter)

                # 递归实现
                head = create_linked_list(original)
                result_rec = reverse_list_recursive(head)
                result_rec_list = linked_list_to_list(result_rec)

                # 栈实现
                head = create_linked_list(original)
                result_stack = reverse_list_stack(head)
                result_stack_list = linked_list_to_list(result_stack)

                # 所有实现应该返回相同的结果
                self.assertEqual(result_iter_list, result_rec_list)
                self.assertEqual(result_iter_list, result_stack_list)

                # 结果应该是原始列表的反转
                expected = original[::-1]
                self.assertEqual(result_iter_list, expected)

    def test_reverse_twice(self):
        """测试反转两次应该得到原始链表"""
        original = [1, 2, 3, 4, 5]

        head = create_linked_list(original)
        reversed_once = reverse_list(head)
        reversed_twice = reverse_list(reversed_once)

        self.assertEqual(linked_list_to_list(reversed_twice), original)

    def test_preserve_nodes(self):
        """测试节点对象保持不变（值相同）"""
        head = create_linked_list([1, 2, 3])
        original_nodes = []
        current = head
        while current:
            original_nodes.append(id(current))
            current = current.next

        result = reverse_list(head)
        result_nodes = []
        current = result
        while current:
            result_nodes.append(id(current))
            current = current.next

        # 节点ID应该相同（只是重新链接）
        self.assertEqual(set(original_nodes), set(result_nodes))


class TestHelperFunctions(unittest.TestCase):
    """测试辅助函数"""

    def test_create_linked_list(self):
        """测试创建链表函数"""
        # 空列表
        self.assertIsNone(create_linked_list([]))

        # 单元素列表
        head = create_linked_list([1])
        self.assertEqual(head.val, 1)
        self.assertIsNone(head.next)

        # 多元素列表
        head = create_linked_list([1, 2, 3])
        self.assertEqual(head.val, 1)
        self.assertEqual(head.next.val, 2)
        self.assertEqual(head.next.next.val, 3)
        self.assertIsNone(head.next.next.next)

    def test_linked_list_to_list(self):
        """测试链表转列表函数"""
        # 空链表
        self.assertEqual(linked_list_to_list(None), [])

        # 单节点
        head = ListNode(1)
        self.assertEqual(linked_list_to_list(head), [1])

        # 多节点
        head = ListNode(1, ListNode(2, ListNode(3)))
        self.assertEqual(linked_list_to_list(head), [1, 2, 3])

    def test_create_and_convert(self):
        """测试创建和转换的往返"""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3, 4, 5],
            [-5, -4, -3, -2, -1],
            [5000, -5000, 0],
        ]

        for values in test_cases:
            with self.subTest(values=values):
                head = create_linked_list(values)
                result = linked_list_to_list(head)
                self.assertEqual(result, values)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
