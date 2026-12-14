import unittest


# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: ListNode
        :type n: int
        :rtype: ListNode
        """
        if not head:
            return None

        ref = head
        while n > 0:
            ref = ref.next
            n -= 1

        if ref is None:
            return head.next
        else:
            main = head
            while ref.next:
                main = main.next
                ref = ref.next

            main.next = main.next.next
            return head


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


class TestRemoveNthFromEnd(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()
        self.helper = LinkedListTestHelper()

    def assertRemoveNthFromEnd(self, arr, n, expected_arr):
        """辅助方法：验证 removeNthFromEnd 结果"""
        head = self.helper.create_linked_list(arr)
        result_head = self.solution.removeNthFromEnd(head, n)
        result_arr = self.helper.linked_list_to_array(result_head)
        self.assertEqual(result_arr, expected_arr,
                        f"Input: {arr}, n={n}, Expected: {expected_arr}, Got: {result_arr}")

    def test_example_1(self):
        """测试示例1: [1,2,3,4,5], n=2 -> [1,2,3,5]"""
        self.assertRemoveNthFromEnd([1, 2, 3, 4, 5], 2, [1, 2, 3, 5])

    def test_example_2(self):
        """测试示例2: [1], n=1 -> []"""
        self.assertRemoveNthFromEnd([1], 1, [])

    def test_example_3(self):
        """测试示例3: [1,2], n=1 -> [1]"""
        self.assertRemoveNthFromEnd([1, 2], 1, [1])

    def test_remove_head_node(self):
        """测试删除头节点: [1,2,3], n=3 -> [2,3]"""
        self.assertRemoveNthFromEnd([1, 2, 3], 3, [2, 3])

    def test_remove_second_node(self):
        """测试删除第二个节点: [1,2,3], n=2 -> [1,3]"""
        self.assertRemoveNthFromEnd([1, 2, 3], 2, [1, 3])

    def test_remove_tail_node(self):
        """测试删除尾节点: [1,2,3], n=1 -> [1,2]"""
        self.assertRemoveNthFromEnd([1, 2, 3], 1, [1, 2])

    def test_two_nodes_remove_first(self):
        """测试两节点删除第一个: [1,2], n=2 -> [2]"""
        self.assertRemoveNthFromEnd([1, 2], 2, [2])

    def test_two_nodes_remove_second(self):
        """测试两节点删除第二个: [1,2], n=1 -> [1]"""
        self.assertRemoveNthFromEnd([1, 2], 1, [1])

    def test_five_nodes_remove_first(self):
        """测试五节点删除第一个: [1,2,3,4,5], n=5 -> [2,3,4,5]"""
        self.assertRemoveNthFromEnd([1, 2, 3, 4, 5], 5, [2, 3, 4, 5])

    def test_five_nodes_remove_middle(self):
        """测试五节点删除中间: [1,2,3,4,5], n=3 -> [1,2,4,5]"""
        self.assertRemoveNthFromEnd([1, 2, 3, 4, 5], 3, [1, 2, 4, 5])

    def test_five_nodes_remove_last(self):
        """测试五节点删除最后一个: [1,2,3,4,5], n=1 -> [1,2,3,4]"""
        self.assertRemoveNthFromEnd([1, 2, 3, 4, 5], 1, [1, 2, 3, 4])

    def test_with_duplicate_values(self):
        """测试包含重复值: [1,1,1,1], n=2 -> [1,1,1]"""
        self.assertRemoveNthFromEnd([1, 1, 1, 1], 2, [1, 1, 1])

    def test_with_zero_values(self):
        """测试包含零值: [0,0,0], n=1 -> [0,0]"""
        self.assertRemoveNthFromEnd([0, 0, 0], 1, [0, 0])

    def test_mixed_values(self):
        """测试混合值: [1,0,2,0,3], n=3 -> [1,0,0,3]"""
        self.assertRemoveNthFromEnd([1, 0, 2, 0, 3], 3, [1, 0, 0, 3])

    def test_max_size_remove_first(self):
        """测试最大长度删除第一个节点"""
        arr = list(range(1, 31))  # [1,2,...,30]
        expected = list(range(2, 31))  # [2,3,...,30]
        self.assertRemoveNthFromEnd(arr, 30, expected)

    def test_max_size_remove_last(self):
        """测试最大长度删除最后一个节点"""
        arr = list(range(1, 31))  # [1,2,...,30]
        expected = list(range(1, 30))  # [1,2,...,29]
        self.assertRemoveNthFromEnd(arr, 1, expected)

    def test_max_size_remove_middle(self):
        """测试最大长度删除中间节点"""
        arr = list(range(1, 31))  # [1,2,...,30]
        expected = list(range(1, 16)) + list(range(17, 31))  # 删除15
        self.assertRemoveNthFromEnd(arr, 16, expected)


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Remove Nth Node From End of List 测试演示")
    print("=" * 60)

    solution = Solution()
    helper = LinkedListTestHelper()

    test_cases = [
        ([1, 2, 3, 4, 5], 2),
        ([1], 1),
        ([1, 2], 1),
        ([1, 2, 3], 3),
        ([1, 0, 2, 0, 3], 3),
    ]

    for arr, n in test_cases:
        head = helper.create_linked_list(arr)
        print(f"原链表: {helper.print_linked_list(head)}")
        print(f"删除倒数第 {n} 个节点")
        result_head = solution.removeNthFromEnd(head, n)
        print(f"结果:   {helper.print_linked_list(result_head)}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)