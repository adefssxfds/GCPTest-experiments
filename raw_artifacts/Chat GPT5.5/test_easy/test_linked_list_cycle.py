from typing import Optional


# =========================
# ListNode 定义
# =========================

class ListNode:

    def __init__(self, x):

        self.val = x
        self.next = None



# =========================
# 被测试函数
# =========================

def has_cycle(head: Optional[ListNode]) -> bool:

    if not head or not head.next:
        return False


    slow = head
    fast = head


    while fast and fast.next:

        slow = slow.next

        fast = fast.next.next


        if slow == fast:
            return True


    return False



def has_cycle_hash_set(head: Optional[ListNode]) -> bool:

    if not head:
        return False


    visited = set()

    current = head


    while current:

        if current in visited:
            return True


        visited.add(current)

        current = current.next


    return False



# =========================
# 测试辅助函数
# =========================


def build_linked_list(values, pos):

    """
    根据数组和pos构造链表

    pos:
    -1 表示无环
    >=0 表示尾节点连接到pos位置节点
    """

    if not values:
        return None


    nodes = [
        ListNode(v)
        for v in values
    ]


    for i in range(len(nodes)-1):

        nodes[i].next = nodes[i+1]


    # 创建环

    if pos >= 0:

        nodes[-1].next = nodes[pos]


    return nodes[0]



# =========================
# 测试代码
# =========================


def test_has_cycle():


    test_cases = [

        # Example 1
        (
            [3,2,0,-4],
            1,
            True
        ),


        # Example 2
        (
            [1,2],
            0,
            True
        ),


        # Example 3
        (
            [1],
            -1,
            False
        ),


        # 空链表

        (
            [],
            -1,
            False
        ),


        # 单节点成环

        (
            [1],
            0,
            True
        ),


        # 多节点无环

        (
            [1,2,3,4,5],
            -1,
            False
        ),


        # 尾节点连接中间节点

        (
            [1,2,3,4,5],
            2,
            True
        ),


        # 大环

        (
            list(range(1000)),
            500,
            True
        )

    ]



    methods = [

        has_cycle,

        has_cycle_hash_set

    ]



    for values, pos, expected in test_cases:


        print(
            "\nTesting:",
            values[:10],
            "pos=",
            pos
        )


        results = []


        for method in methods:


            head = build_linked_list(
                values,
                pos
            )


            result = method(head)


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

        assert len(set(results)) == 1



    print(
        "\nAll has cycle tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_has_cycle()