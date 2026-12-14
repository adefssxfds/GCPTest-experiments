import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution(object):
    def reverseKGroup(self, head, k):
        if head:
            slow = head  # the mover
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
class TestReverseKGroup(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: [1,2,3,4,5], k=2"""
        head = list_to_linked_list([1, 2, 3, 4, 5])
        result_head = self.solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 5]
        self.assertEqual(linked_list_to_list(result_head), expected)

    def test_example_2(self):
        """测试示例 2: [1,2,3,4,5], k=3"""
        head = list_to_linked_list([1, 2, 3, 4, 5])
        result_head = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 4, 5]
        self.assertEqual(linked_list_to_list(result_head), expected)

    def test_exact_multiple(self):
        """测试: 链表长度刚好是 k 的整数倍"""
        head = list_to_linked_list([1, 2, 3, 4])
        result_head = self.solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3]
        self.assertEqual(linked_list_to_list(result_head), expected)

    def test_k_equals_1(self):
        """边界测试: k=1 (相当于不翻转)"""
        head = list_to_linked_list([1, 2, 3])
        result_head = self.solution.reverseKGroup(head, 1)
        expected = [1, 2, 3]
        self.assertEqual(linked_list_to_list(result_head), expected)

    def test_k_equals_length(self):
        """边界测试: k 等于链表长度"""
        head = list_to_linked_list([1, 2, 3])
        result_head = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1]
        self.assertEqual(linked_list_to_list(result_head), expected)

    def test_single_node(self):
        """边界测试: 只有一个节点"""
        head = list_to_linked_list([1])
        result_head = self.solution.reverseKGroup(head, 1)
        expected = [1]
        self.assertEqual(linked_list_to_list(result_head), expected)

    def test_remaining_nodes(self):
        """测试: 尾部剩余节点不足 k 个"""
        head = list_to_linked_list([1, 2, 3, 4, 5, 6, 7])
        result_head = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 6, 5, 4, 7]
        self.assertEqual(linked_list_to_list(result_head), expected)


if __name__ == "__main__":
    unittest.main()
