id="merge_k_lists_test01"
from typing import List, Optional
import heapq


class ListNode:

    def __init__(self, val=0, next=None):

        self.val = val
        self.next = next



# ==========================
# 题目代码
# ==========================

def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:

    if not lists:
        return None


    def merge_two_lists(l1, l2):

        dummy = ListNode(0)
        current = dummy


        while l1 and l2:

            if l1.val <= l2.val:

                current.next = l1
                l1 = l1.next

            else:

                current.next = l2
                l2 = l2.next


            current = current.next


        current.next = l1 if l1 else l2

        return dummy.next



    def merge_helper(start, end):

        if start == end:

            return lists[start]


        if start > end:

            return None


        mid = (start + end) // 2


        left = merge_helper(start, mid)

        right = merge_helper(mid + 1, end)


        return merge_two_lists(left, right)



    return merge_helper(0, len(lists)-1)




# ==========================
# 测试辅助函数
# ==========================

def build_linked_list(values):

    dummy = ListNode(0)

    current = dummy


    for value in values:

        current.next = ListNode(value)

        current = current.next


    return dummy.next



def linked_list_to_array(head):

    result = []

    while head:

        result.append(head.val)

        head = head.next


    return result




# ==========================
# 测试代码
# ==========================

def test_merge_k_lists():


    test_cases = [

        # Example 1
        (
            [
                [1,4,5],
                [1,3,4],
                [2,6]
            ],
            [1,1,2,3,4,4,5,6]
        ),


        # Example 2
        (
            [],
            []
        ),


        # Example 3
        (
            [[]],
            []
        ),


        # 单个链表
        (
            [
                [1,2,3]
            ],
            [1,2,3]
        ),


        # 多个空链表
        (
            [
                [],
                [],
                []
            ],
            []
        ),


        # 重复元素
        (
            [
                [1,1,1],
                [1,1],
                [1]
            ],
            [1,1,1,1,1,1]
        ),


        # 负数
        (
            [
                [-5,-3,-1],
                [-4,-2,0]
            ],
            [-5,-4,-3,-2,-1,0]
        ),


        # 单节点
        (
            [
                [5],
                [1],
                [3]
            ],
            [1,3,5]
        ),


        # 不同长度
        (
            [
                [1,10],
                [2,3,4,5],
                [6,7,8,9]
            ],
            [1,2,3,4,5,6,7,8,9,10]
        ),


        # 一个长链表
        (
            [
                list(range(10))
            ],
            list(range(10))
        )
    ]



    for lists_data, expected in test_cases:


        linked_lists = []


        for values in lists_data:

            linked_lists.append(
                build_linked_list(values)
            )



        result_head = merge_k_lists(
            linked_lists
        )


        result = linked_list_to_array(
            result_head
        )


        print(
            f"Input: {lists_data}"
        )

        print(
            f"Output: {result}"
        )

        print(
            f"Expected: {expected}"
        )

        print("------------------------")


        assert result == expected, (

            f"Test failed!\n"
            f"Input={lists_data}\n"
            f"Expected={expected}\n"
            f"Got={result}"

        )


    print(
        "All merge_k_lists tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_merge_k_lists()