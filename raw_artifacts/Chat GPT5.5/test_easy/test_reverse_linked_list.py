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

def reverse_list(
    head: Optional[ListNode]
) -> Optional[ListNode]:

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



def reverse_list_recursive(
    head: Optional[ListNode]
) -> Optional[ListNode]:

    if not head or not head.next:

        return head


    reversed_head = (
        reverse_list_recursive(
            head.next
        )
    )


    head.next.next = head

    head.next = None


    return reversed_head



def reverse_list_stack(
    head: Optional[ListNode]
) -> Optional[ListNode]:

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



# =========================
# 链表工具函数
# =========================

def array_to_list(
    arr
):

    if not arr:

        return None


    head = ListNode(
        arr[0]
    )

    curr = head


    for val in arr[1:]:

        curr.next = ListNode(
            val
        )

        curr = curr.next


    return head



def list_to_array(
    head
):

    result = []

    curr = head

    visited = set()


    while curr:

        # 防止出现环

        assert id(curr) not in visited, (
            "Linked list contains cycle!"
        )


        visited.add(
            id(curr)
        )


        result.append(
            curr.val
        )

        curr = curr.next


    return result



# =========================
# 测试代码
# =========================

def test_reverse_list():


    test_cases = [

        # Example 1

        (
            [1,2,3,4,5],
            [5,4,3,2,1]
        ),


        # Example 2

        (
            [1,2],
            [2,1]
        ),


        # Example 3

        (
            [],
            []
        ),


        # 单节点

        (
            [1],
            [1]
        ),


        # 负数

        (
            [-1,-2,-3],
            [-3,-2,-1]
        ),


        # 重复元素

        (
            [1,1,2,2],
            [2,2,1,1]
        )

    ]



    methods = [

        reverse_list,

        reverse_list_recursive,

        reverse_list_stack

    ]



    for arr, expected in test_cases:


        print(
            "\nTesting:",
            arr
        )


        results = []


        for method in methods:


            head = array_to_list(
                arr
            )


            reversed_head = method(
                head
            )


            result = list_to_array(
                reversed_head
            )


            results.append(
                result
            )


            print(
                method.__name__,
                "=>",
                result
            )


            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, got {result}"
            )



        # 三种方法一致

        assert (
            results[0]
            ==
            results[1]
            ==
            results[2]
        )



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        length = random.randint(
            0,
            100
        )


        arr = [

            random.randint(
                -5000,
                5000
            )

            for _ in range(length)

        ]


        expected = arr[::-1]


        for method in methods:


            head = array_to_list(
                arr
            )


            result = list_to_array(
                method(head)
            )


            assert result == expected



    # =========================
    # 最大规模测试
    # =========================

    print(
        "\nTesting maximum size..."
    )


    arr = list(
        range(5000)
    )


    expected = arr[::-1]


    for method in methods:


        head = array_to_list(
            arr
        )


        result = list_to_array(
            method(head)
        )


        assert result == expected



    print(
        "\nAll reverse list tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_reverse_list()