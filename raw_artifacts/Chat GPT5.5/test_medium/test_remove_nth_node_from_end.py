# ======================================
# Linked List Node
# ======================================

class ListNode(object):

    def __init__(self, val=0, next=None):

        self.val = val

        self.next = next





# ======================================
# Solution
# ======================================

class Solution(object):

    def removeNthFromEnd(self, head, n):

        if not head:

            return None


        ref = head


        while n > 0:

            ref = ref.next

            n -= 1



        if ref is None:

            return head.next



        main = head


        while ref.next:

            main = main.next

            ref = ref.next



        main.next = main.next.next


        return head





# ======================================
# 工具函数
# ======================================

def build_linked_list(nums):

    if not nums:

        return None


    dummy = ListNode(0)

    cur = dummy


    for num in nums:

        cur.next = ListNode(num)

        cur = cur.next


    return dummy.next





def linked_list_to_list(head):

    result = []


    while head:

        result.append(head.val)

        head = head.next


    return result





# ======================================
# Example Test
# ======================================

def test_examples():

    solution = Solution()


    tests = [

        (
            [1,2,3,4,5],
            2,
            [1,2,3,5]
        ),


        (
            [1],
            1,
            []
        ),


        (
            [1,2],
            1,
            [1]
        )

    ]



    for nums, n, expected in tests:


        head = build_linked_list(nums)


        result = solution.removeNthFromEnd(
            head,
            n
        )


        result_list = linked_list_to_list(
            result
        )


        assert result_list == expected, (

            f"Example failed\n"
            f"input={nums}, n={n}\n"
            f"expected={expected}\n"
            f"got={result_list}"

        )


    print(
        "Example tests passed!"
    )





# ======================================
# Edge Case Test
# ======================================

def test_edge_cases():

    solution = Solution()


    tests = [

        # 删除唯一节点

        (
            [5],
            1,
            []
        ),


        # 删除头节点

        (
            [1,2,3],
            3,
            [2,3]
        ),


        # 删除尾节点

        (
            [1,2,3],
            1,
            [1,2]
        ),


        # 删除中间节点

        (
            [1,2,3,4],
            2,
            [1,2,4]
        ),


        # 两节点删除第一个

        (
            [1,2],
            2,
            [2]
        )

    ]



    for nums,n,expected in tests:


        head = build_linked_list(nums)


        result = solution.removeNthFromEnd(
            head,
            n
        )


        assert linked_list_to_list(result) == expected, (

            f"Edge failed\n"
            f"input={nums}, n={n}\n"
            f"expected={expected}\n"
            f"got={linked_list_to_list(result)}"

        )


    print(
        "Edge tests passed!"
    )





# ======================================
# 暴力验证
# 使用数组方式删除
# ======================================

def brute_force(nums,n):

    index = len(nums)-n


    return (
        nums[:index]
        +
        nums[index+1:]
    )





# ======================================
# Random Test
# ======================================

import random


def random_test():

    solution = Solution()


    print(
        "Running random tests..."
    )


    for _ in range(1000):


        length = random.randint(
            1,
            30
        )


        nums = [

            random.randint(0,100)

            for _ in range(length)

        ]


        n = random.randint(
            1,
            length
        )



        expected = brute_force(
            nums,
            n
        )


        head = build_linked_list(
            nums
        )


        result = solution.removeNthFromEnd(
            head,
            n
        )


        result_list = linked_list_to_list(
            result
        )



        assert result_list == expected, (

            f"Random failed\n"
            f"input={nums}\n"
            f"n={n}\n"
            f"expected={expected}\n"
            f"got={result_list}"

        )


    print(
        "Random tests passed!"
    )





# ======================================
# Maximum Constraint Test
# sz <= 30
# ======================================

def performance_test():

    solution = Solution()


    nums = list(
        range(30)
    )


    n = 15


    head = build_linked_list(
        nums
    )


    result = solution.removeNthFromEnd(
        head,
        n
    )


    result_list = linked_list_to_list(
        result
    )


    assert len(result_list) == 29


    print(
        "Performance test passed!"
    )





# ======================================
# Main
# ======================================

if __name__ == "__main__":


    test_examples()


    test_edge_cases()


    random_test()


    performance_test()


    print(
        "\n=========================="
    )

    print(
        "All tests passed successfully!"
    )

    print(
        "=========================="
    )