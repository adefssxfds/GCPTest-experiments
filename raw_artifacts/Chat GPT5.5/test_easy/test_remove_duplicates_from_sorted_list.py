from typing import Optional
import random


# =========================
# 链表定义
# =========================

class ListNode:

    def __init__(
        self,
        val=0,
        next=None
    ):
        self.val = val
        self.next = next



# =========================
# 被测试函数
# =========================

def delete_duplicates(
    head: Optional[ListNode]
) -> Optional[ListNode]:

    if not head:

        return None


    curr = head


    while curr and curr.next:


        if curr.val == curr.next.val:

            curr.next = curr.next.next


        else:

            curr = curr.next


    return head



def delete_duplicates_recursive(
    head: Optional[ListNode]
) -> Optional[ListNode]:

    if not head or not head.next:

        return head


    head.next = (
        delete_duplicates_recursive(
            head.next
        )
    )


    if head.val == head.next.val:

        return head.next


    return head



# =========================
# 链表工具函数
# =========================

def array_to_list(
    arr: list[int]
) -> Optional[ListNode]:

    if not arr:

        return None


    head = ListNode(arr[0])

    curr = head


    for val in arr[1:]:

        curr.next = ListNode(val)

        curr = curr.next


    return head



def list_to_array(
    head: Optional[ListNode]
) -> list[int]:

    result = []

    curr = head


    while curr:

        result.append(
            curr.val
        )

        curr = curr.next


    return result



# =========================
# 测试代码
# =========================

def test_delete_duplicates():


    test_cases = [

        # Example 1

        (
            [1,1,2],
            [1,2]
        ),


        # Example 2

        (
            [1,1,2,3,3],
            [1,2,3]
        ),


        # 空链表

        (
            [],
            []
        ),


        # 单节点

        (
            [1],
            [1]
        ),


        # 无重复

        (
            [1,2,3,4],
            [1,2,3,4]
        ),


        # 全部重复

        (
            [5,5,5,5],
            [5]
        ),


        # 多组重复

        (
            [1,1,1,2,2,3,4,4,5],
            [1,2,3,4,5]
        ),


        # 负数

        (
            [-3,-3,-2,-1,-1],
            [-3,-2,-1]
        ),


        # 最大边界模拟

        (
            [1]*100 +
            [2]*100 +
            [3]*100,

            [1,2,3]
        )

    ]



    methods = [

        delete_duplicates,

        delete_duplicates_recursive

    ]



    for arr, expected in test_cases:


        print(
            "\nTesting:",
            arr[:20],
            "..."
            if len(arr) > 20
            else ""
        )


        results = []


        for method in methods:


            head = array_to_list(
                arr
            )


            result_head = method(
                head
            )


            result = list_to_array(
                result_head
            )


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, "
                f"got {result}"
            )



        # 两种算法结果一致

        assert results[0] == results[1]



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        length = random.randint(
            0,
            300
        )


        # 生成有序链表

        arr = sorted(
            random.randint(
                -100,
                100
            )
            for _ in range(length)
        )


        expected = sorted(
            set(arr)
        )


        for method in methods:


            head = array_to_list(
                arr
            )


            result = list_to_array(
                method(head)
            )


            assert result == expected



    print(
        "\nAll delete duplicates tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_delete_duplicates()