import unittest


class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def reverseKGroup(self, head, k):
        if head:
            slow = head
            while slow:
                group = []
                while slow and len(group) < k:
                    group.append(slow)
                    slow = slow.next
                    if not slow and len(group) < k:
                        return head
                for i in range(k // 2):
                    group[i].val, group[k - i - 1].val = (
                        group[k - i - 1].val,
                        group[i].val,
                    )
        return head


# Helper functions for testing
def create_linked_list(values):
    """Create a linked list from a list of values"""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """Convert linked list to list of values"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def is_valid_linked_list(head):
    """Check if linked list has no cycles and is properly formed"""
    seen = set()
    current = head
    while current:
        if current in seen:
            return False
        seen.add(current)
        current = current.next
    return True


class TestReverseKGroup(unittest.TestCase):
    def test_example1(self):
        """测试示例1: k=2, [1,2,3,4,5] -> [2,1,4,3,5]"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_example2(self):
        """测试示例2: k=3, [1,2,3,4,5] -> [3,2,1,4,5]"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 4, 5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_single_node(self):
        """测试单个节点"""
        solution = Solution()
        head = create_linked_list([1])
        result = solution.reverseKGroup(head, 1)
        expected = [1]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_1(self):
        """测试k=1（不反转）"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 1)
        expected = [1, 2, 3, 4, 5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_length(self):
        """测试k等于链表长度"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 5)
        expected = [5, 4, 3, 2, 1]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_perfect_multiple(self):
        """测试完美整除的情况"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6])
        result = solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 6, 5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_not_perfect_multiple(self):
        """测试不能整除的情况"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7])
        result = solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 6, 5, 4, 7]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_greater_than_length(self):
        """测试k大于链表长度（虽然约束说k<=长度）"""
        solution = Solution()
        head = create_linked_list([1, 2, 3])
        result = solution.reverseKGroup(head, 5)
        expected = [1, 2, 3]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_empty_list(self):
        """测试空链表"""
        solution = Solution()
        head = None
        result = solution.reverseKGroup(head, 2)
        self.assertIsNone(result)

    def test_negative_values(self):
        """测试负数值"""
        solution = Solution()
        head = create_linked_list([-1, -2, -3, -4, -5])
        result = solution.reverseKGroup(head, 2)
        expected = [-2, -1, -4, -3, -5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_large_values(self):
        """测试大数值"""
        solution = Solution()
        head = create_linked_list([1000, 2000, 3000, 4000, 5000])
        result = solution.reverseKGroup(head, 3)
        expected = [3000, 2000, 1000, 4000, 5000]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_reverse_multiple_groups(self):
        """测试反转多个组"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9])
        result = solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 6, 5, 4, 9, 8, 7]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_2_long_list(self):
        """测试k=2的长列表"""
        solution = Solution()
        head = create_linked_list(list(range(1, 21)))
        result = solution.reverseKGroup(head, 2)
        expected = []
        for i in range(1, 21, 2):
            expected.extend([i + 1, i])
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_3_long_list(self):
        """测试k=3的长列表"""
        solution = Solution()
        head = create_linked_list(list(range(1, 16)))
        result = solution.reverseKGroup(head, 3)
        expected = []
        for i in range(1, 16, 3):
            group = list(range(i, min(i + 3, 16)))
            if len(group) == 3:
                expected.extend(group[::-1])
            else:
                expected.extend(group)
        self.assertEqual(linked_list_to_list(result), expected)

    def test_structure_integrity(self):
        """测试链表结构完整性"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 2)
        # 检查链表是否有效（无环）
        self.assertTrue(is_valid_linked_list(result))
        # 检查节点是否被重用而不是新建
        self.assertEqual(linked_list_to_list(result), [2, 1, 4, 3, 5])

    def test_odd_number_of_groups(self):
        """测试奇数个组"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_4(self):
        """测试k=4"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
        result = solution.reverseKGroup(head, 4)
        expected = [4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_5_with_remainder(self):
        """测试k=5有余数"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
        result = solution.reverseKGroup(head, 5)
        expected = [5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 11, 12, 13]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_all_same_values(self):
        """测试所有值相同"""
        solution = Solution()
        head = create_linked_list([1, 1, 1, 1, 1, 1])
        result = solution.reverseKGroup(head, 3)
        expected = [1, 1, 1, 1, 1, 1]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_alternating_values(self):
        """测试交替值"""
        solution = Solution()
        head = create_linked_list([1, 0, 1, 0, 1, 0, 1, 0])
        result = solution.reverseKGroup(head, 2)
        expected = [0, 1, 0, 1, 0, 1, 0, 1]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_length_minus_one(self):
        """测试k等于长度减1"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 4)
        expected = [4, 3, 2, 1, 5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_k_equals_2_with_odd_length(self):
        """测试k=2且长度为奇数"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5])
        result = solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 5]
        self.assertEqual(linked_list_to_list(result), expected)

    def test_multiple_reversals(self):
        """测试多次反转的累积效果"""
        solution = Solution()
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8])
        # 第一次反转
        head = solution.reverseKGroup(head, 3)
        expected1 = [3, 2, 1, 6, 5, 4, 7, 8]
        self.assertEqual(linked_list_to_list(head), expected1)

        # 第二次反转（重新创建链表）
        head2 = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8])
        head2 = solution.reverseKGroup(head2, 2)
        expected2 = [2, 1, 4, 3, 6, 5, 8, 7]
        self.assertEqual(linked_list_to_list(head2), expected2)


if __name__ == "__main__":
    unittest.main()
