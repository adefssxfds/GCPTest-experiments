# Definition for singly-linked list.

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


# ===========================
# 测试辅助函数
# ===========================

def create_linked_list(nums):
    """
    数组 -> 链表
    """
    if not nums:
        return None

    head = ListNode(nums[0])
    current = head

    for num in nums[1:]:
        current.next = ListNode(num)
        current = current.next

    return head


def linked_list_to_list(head):
    """
    链表 -> 数组
    """
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# ===========================
# 测试代码
# ===========================

def test_swapPairs():

    solution = Solution()

    test_cases = [
        {
            "input": [1, 2, 3, 4],
            "expected": [2, 1, 4, 3]
        },

        {
            "input": [1, 2],
            "expected": [2, 1]
        },

        {
            "input": [1],
            "expected": [1]
        },

        {
            "input": [],
            "expected": []
        },

        {
            "input": [1, 2, 3],
            "expected": [2, 1, 3]
        },

        {
            "input": [1, 2, 3, 4, 5],
            "expected": [2, 1, 4, 3, 5]
        },

        {
            "input": [-1, 0, 1, 2],
            "expected": [0, -1, 2, 1]
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):

        head = create_linked_list(case["input"])

        result_head = solution.swapPairs(head)

        result = linked_list_to_list(result_head)


        if result == case["expected"]:
            print(f"Test {i + 1}: Passed ✅")
            passed += 1
        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Input:", case["input"])
            print("Output:", result)
            print("Expected:", case["expected"])


    print("\n====================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("====================")


# 运行测试
test_swapPairs()