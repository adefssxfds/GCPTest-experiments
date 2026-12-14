from typing import Optional


# =========================
# ListNode 定义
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

def merge_two_lists(
    list1: Optional[ListNode],
    list2: Optional[ListNode]
) -> Optional[ListNode]:


    dummy = ListNode(0)

    current = dummy


    while list1 and list2:


        if list1.val <= list2.val:

            current.next = list1

            list1 = list1.next

        else:

            current.next = list2

            list2 = list2.next


        current = current.next



    current.next = (
        list1
        if list1
        else list2
    )


    return dummy.next



def merge_two_lists_recursive(
    list1: Optional[ListNode],
    list2: Optional[ListNode]
) -> Optional[ListNode]:


    if not list1:

        return list2


    if not list2:

        return list1


    if list1.val <= list2.val:

        list1.next = merge_two_lists_recursive(
            list1.next,
            list2
        )

        return list1


    else:

        list2.next = merge_two_lists_recursive(
            list1,
            list2.next
        )

        return list2



def merge_two_lists_in_place(
    list1: Optional[ListNode],
    list2: Optional[ListNode]
) -> Optional[ListNode]:


    if not list1:

        return list2


    if not list2:

        return list1



    if list1.val > list2.val:

        list1, list2 = list2, list1



    head = list1



    while list1.next and list2:


        if list1.next.val <= list2.val:

            list1 = list1.next


        else:

            temp = list2.next

            list2.next = list1.next

            list1.next = list2

            list2 = temp

            list1 = list1.next



    if list2:

        list1.next = list2



    return head



# =========================
# 测试辅助函数
# =========================

def build_list(values):

    """
    数组 -> 链表
    """

    dummy = ListNode(0)

    current = dummy


    for v in values:

        current.next = ListNode(v)

        current = current.next


    return dummy.next



def linked_list_to_list(head):

    """
    链表 -> 数组
    """

    result = []


    while head:

        result.append(head.val)

        head = head.next


    return result



def is_sorted(head):

    """
    验证链表是否升序
    """

    while head and head.next:

        if head.val > head.next.val:

            return False

        head = head.next


    return True



# =========================
# 测试代码
# =========================

def test_merge_two_lists():


    test_cases = [

        # Example 1

        (
            [1,2,4],
            [1,3,4],
            [1,1,2,3,4,4]
        ),


        # Example 2

        (
            [],
            [],
            []
        ),


        # Example 3

        (
            [],
            [0],
            [0]
        ),


        # 一个为空

        (
            [1,2,3],
            [],
            [1,2,3]
        ),


        # 重复元素

        (
            [1,1,2],
            [1,2,2],
            [1,1,1,2,2,2]
        ),


        # 负数

        (
            [-5,-2,0],
            [-3,-1,4],
            [-5,-3,-2,-1,0,4]
        ),


        # 长度不同

        (
            [1,5,9,20],
            [2],
            [1,2,5,9,20]
        )

    ]



    methods = [

        merge_two_lists,

        merge_two_lists_recursive,

        merge_two_lists_in_place

    ]



    for list1_values, list2_values, expected in test_cases:


        print(
            "\nTesting:",
            list1_values,
            list2_values
        )


        results = []


        for method in methods:


            list1 = build_list(
                list1_values
            )

            list2 = build_list(
                list2_values
            )


            merged = method(
                list1,
                list2
            )


            result = linked_list_to_list(
                merged
            )


            results.append(result)


            print(
                method.__name__,
                "=>",
                result
            )


            # 验证结果

            assert result == expected, (
                f"{method.__name__} failed: "
                f"expected {expected}, "
                f"got {result}"
            )


            # 验证有序

            assert is_sorted(
                merged
            )



        # 三种方法一致

        assert len(
            set(
                tuple(r)
                for r in results
            )
        ) == 1



    # =========================
    # 随机测试
    # =========================

    import random


    print(
        "\nTesting random cases..."
    )


    for _ in range(100):


        a = sorted(
            [
                random.randint(-100,100)
                for _ in range(
                    random.randint(0,50)
                )
            ]
        )


        b = sorted(
            [
                random.randint(-100,100)
                for _ in range(
                    random.randint(0,50)
                )
            ]
        )


        expected = sorted(
            a+b
        )


        for method in methods:


            l1 = build_list(a)

            l2 = build_list(b)


            result = linked_list_to_list(
                method(l1,l2)
            )


            assert result == expected



    print(
        "\nAll merge two lists tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_merge_two_lists()