# ======================================
# Linked List Node
# ======================================

class ListNode(object):

    def __init__(self, x):

        self.val = x

        self.next = None





# ======================================
# Solution
# ======================================

class Solution(object):

    def reverseBetween(self, head, m, n):

        if m == n:

            return head



        result = ListNode(0)

        result.next = head


        prev = result



        for _ in range(m-1):

            prev = prev.next



        reverse = None

        curr = prev.next



        for _ in range(n-m+1):

            temp = curr.next

            curr.next = reverse

            reverse = curr

            curr = temp



        prev.next.next = curr

        prev.next = reverse



        return result.next





# ======================================
# Linked List 工具函数
# ======================================

def build_linked_list(nums):

    if not nums:

        return None


    dummy = ListNode(0)

    curr = dummy


    for num in nums:

        curr.next = ListNode(num)

        curr = curr.next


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
            4,
            [1,4,3,2,5]
        ),


        (
            [5],
            1,
            1,
            [5]
        )

    ]



    for nums,m,n,expected in tests:


        head = build_linked_list(nums)


        result = solution.reverseBetween(
            head,
            m,
            n
        )


        result_list = linked_list_to_list(
            result
        )


        assert result_list == expected, (

            f"Example failed\n"
            f"input={nums}, m={m}, n={n}\n"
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

        # 不需要反转

        (
            [1,2,3],
            1,
            1,
            [1,2,3]
        ),


        (
            [1,2,3],
            3,
            3,
            [1,2,3]
        ),


        # 从头开始

        (
            [1,2,3,4],
            1,
            3,
            [3,2,1,4]
        ),


        # 反转整个链表

        (
            [1,2,3,4,5],
            1,
            5,
            [5,4,3,2,1]
        ),


        # 反转尾部

        (
            [1,2,3,4,5],
            3,
            5,
            [1,2,5,4,3]
        ),


        # 中间两个

        (
            [1,2,3],
            2,
            3,
            [1,3,2]
        )

    ]



    for nums,m,n,expected in tests:


        head = build_linked_list(nums)


        result = solution.reverseBetween(
            head,
            m,
            n
        )


        assert linked_list_to_list(result) == expected, (

            f"Edge failed\n"
            f"input={nums},m={m},n={n}\n"
            f"expected={expected}\n"
            f"got={linked_list_to_list(result)}"

        )


    print(
        "Edge tests passed!"
    )





# ======================================
# 暴力验证
# 数组模拟反转
# ======================================

def brute_force(nums,m,n):

    result = nums[:]


    result[m-1:n] = reversed(
        result[m-1:n]
    )


    return result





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


        nums = list(
            range(length)
        )


        random.shuffle(nums)



        m = random.randint(
            1,
            length
        )


        n = random.randint(
            m,
            length
        )



        expected = brute_force(
            nums,
            m,
            n
        )



        head = build_linked_list(
            nums
        )


        result = solution.reverseBetween(
            head,
            m,
            n
        )


        result_list = linked_list_to_list(
            result
        )



        assert result_list == expected, (

            f"Random failed\n"
            f"input={nums}\n"
            f"m={m}, n={n}\n"
            f"expected={expected}\n"
            f"got={result_list}"

        )


    print(
        "Random tests passed!"
    )





# ======================================
# Maximum Length Test
# ======================================

def performance_test():

    solution = Solution()


    nums = list(
        range(30)
    )


    head = build_linked_list(
        nums
    )


    result = solution.reverseBetween(
        head,
        5,
        25
    )


    result_list = linked_list_to_list(
        result
    )


    assert len(result_list) == 30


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