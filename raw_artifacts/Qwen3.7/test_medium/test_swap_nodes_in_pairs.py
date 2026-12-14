import unittest


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def swapPairs(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        if head is None:
            return head
        
        ref = head
        
        while ref is not None and ref.next is not None:
            ref.val, ref.next.val = ref.next.val, ref.val
            ref = ref.next.next
            
        return head


class TestSwapPairs(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def create_list(self, values):
        """辅助方法：根据值列表创建链表"""
        if not values:
            return None
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head

    def linked_list_to_list(self, head):
        """辅助方法：将链表转换为值列表"""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result

    def assertSwapPairs(self, input_values, expected_values):
        """辅助方法：验证 swapPairs 结果"""
        head = self.create_list(input_values)
        result_head = self.solution.swapPairs(head)
        result = self.linked_list_to_list(result_head)
        self.assertEqual(result, expected_values,
                        f"Input: {input_values}\n"
                        f"Expected: {expected_values}\n"
                        f"Got: {result}")

    def test_empty_list(self):
        """测试空链表"""
        self.assertSwapPairs([], [])

    def test_single_node(self):
        """测试单节点链表"""
        self.assertSwapPairs([1], [1])

    def test_two_nodes(self):
        """测试两个节点"""
        self.assertSwapPairs([1, 2], [2, 1])

    def test_three_nodes(self):
        """测试三个节点"""
        self.assertSwapPairs([1, 2, 3], [2, 1, 3])

    def test_four_nodes(self):
        """测试四个节点"""
        self.assertSwapPairs([1, 2, 3, 4], [2, 1, 4, 3])

    def test_five_nodes(self):
        """测试五个节点"""
        self.assertSwapPairs([1, 2, 3, 4, 5], [2, 1, 4, 3, 5])

    def test_six_nodes(self):
        """测试六个节点"""
        self.assertSwapPairs([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5])

    def test_with_negative_numbers(self):
        """测试包含负数的链表"""
        self.assertSwapPairs([-1, -2, -3, -4], [-2, -1, -4, -3])

    def test_with_mixed_numbers(self):
        """测试包含正负混合数的链表"""
        self.assertSwapPairs([-1, 2, -3, 4, -5], [2, -1, 4, -3, -5])

    def test_with_zeros(self):
        """测试包含0的链表"""
        self.assertSwapPairs([0, 1, 0, 2], [1, 0, 2, 0])

    def test_with_duplicate_values(self):
        """测试包含重复值的链表"""
        self.assertSwapPairs([1, 1, 2, 2, 3, 3], [1, 1, 2, 2, 3, 3])

    def test_large_values(self):
        """测试大数值"""
        self.assertSwapPairs([100, 200, 300, 400], [200, 100, 400, 300])

    def test_odd_length_list(self):
        """测试奇数长度链表（最后一个节点不交换）"""
        self.assertSwapPairs([1, 2, 3, 4, 5, 6, 7], [2, 1, 4, 3, 6, 5, 7])

    def test_even_length_list(self):
        """测试偶数长度链表（所有节点都成对交换）"""
        self.assertSwapPairs([1, 2, 3, 4, 5, 6, 7, 8], [2, 1, 4, 3, 6, 5, 8, 7])

    def test_result_is_same_object(self):
        """测试返回的链表头节点是原链表的头节点（交换的是值而非节点）"""
        head = self.create_list([1, 2, 3, 4])
        original_head = head
        result_head = self.solution.swapPairs(head)
        # 因为是交换值，头节点对象本身没有改变
        self.assertIs(result_head, original_head)

    def test_original_structure_preserved(self):
        """测试链表结构（next指针）在交换后仍然正确"""
        head = self.create_list([1, 2, 3, 4, 5])
        result_head = self.solution.swapPairs(head)
        # 检查链表结构是否完整，没有断链或成环
        values = self.linked_list_to_list(result_head)
        self.assertEqual(values, [2, 1, 4, 3, 5])
        # 检查最后一个节点的next为None
        current = result_head
        while current.next:
            current = current.next
        self.assertIsNone(current.next)


def print_linked_list(head, label=""):
    """辅助函数：格式化打印链表"""
    values = []
    current = head
    while current:
        values.append(str(current.val))
        current = current.next
    print(f"{label}{' -> '.join(values) if values else 'Empty'}")


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Swap Pairs (两两交换链表节点) 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [],
        [1],
        [1, 2],
        [1, 2, 3],
        [1, 2, 3, 4],
        [1, 2, 3, 4, 5],
        [-1, 2, -3, 4],
    ]

    for values in test_cases:
        head = solution.create_list(values) if hasattr(solution, 'create_list') else None
        # 重新创建，因为上面的 create_list 是测试类的方法
        head = ListNode(values[0]) if values else None
        current = head
        for val in values[1:]:
            if current:
                current.next = ListNode(val)
                current = current.next
        
        print_linked_list(head, "原链表: ")
        result_head = solution.swapPairs(head)
        print_linked_list(result_head, "交换后: ")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)