# ==========================
# 链表节点定义
# ==========================

class ListNode(object):

    def __init__(self, x=0):
        self.val = x
        self.next = None



# ==========================
# Solution
# ==========================

class Solution(object):

    def reverseKGroup(self, head, k):

        if not head or k == 1:
            return head


        dummy = ListNode(0)
        dummy.next = head

        prev_group = dummy


        while True:

            # 找到当前组的第 k 个节点
            kth = prev_group

            for _ in range(k):

                kth = kth.next

                if not kth:
                    return dummy.next


            group_next = kth.next


            # 反转当前 k 个节点
            prev = group_next
            curr = prev_group.next


            while curr != group_next:

                temp = curr.next

                curr.next = prev

                prev = curr

                curr = temp


            # 连接前后节点
            temp = prev_group.next

            prev_group.next = kth

            prev_group = temp



# ==========================
# 测试辅助函数
# ==========================

def build_linked_list(values):

    if not values:
        return None


    head = ListNode(values[0])

    current = head


    for value in values[1:]:

        current.next = ListNode(value)

        current = current.next


    return head



def linked_list_to_list(head):

    result = []

    while head:

        result.append(head.val)

        head = head.next


    return result



# ==========================
# 测试代码
# ==========================

def test_reverseKGroup():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "input": [1,2,3,4,5],
            "k": 2,
            "expected": [2,1,4,3,5]
        },


        # Example 2
        {
            "input": [1,2,3,4,5],
            "k": 3,
            "expected": [3,2,1,4,5]
        },


        # k 等于链表长度
        {
            "input": [1,2,3,4],
            "k": 4,
            "expected": [4,3,2,1]
        },


        # k = 1 不改变
        {
            "input": [1,2,3],
            "k": 1,
            "expected": [1,2,3]
        },


        # 空链表
        {
            "input": [],
            "k": 3,
            "expected": []
        },


        # 节点数量不足 k
        {
            "input": [1,2],
            "k": 3,
            "expected": [1,2]
        },


        # 单节点
        {
            "input": [1],
            "k": 1,
            "expected": [1]
        },


        # 多组反转
        {
            "input": [1,2,3,4,5,6],
            "k": 3,
            "expected": [3,2,1,6,5,4]
        }

    ]



    for case in test_cases:


        values = case["input"]

        k = case["k"]

        expected = case["expected"]



        head = build_linked_list(values)


        result_head = solution.reverseKGroup(
            head,
            k
        )


        result = linked_list_to_list(
            result_head
        )


        print(
            f"Input={values}, k={k}"
        )

        print(
            f"Output={result}, Expected={expected}"
        )


        assert result == expected, (

            f"Test failed!\n"
            f"Input={values}, k={k}\n"
            f"Expected={expected}\n"
            f"Got={result}"
        )


    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_reverseKGroup()