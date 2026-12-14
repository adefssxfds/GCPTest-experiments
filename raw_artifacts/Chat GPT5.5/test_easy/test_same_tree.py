from typing import Optional
import random


# =========================
# 二叉树定义
# =========================

class TreeNode:

    def __init__(
        self,
        val=0,
        left=None,
        right=None
    ):
        self.val = val
        self.left = left
        self.right = right



# =========================
# 被测试函数
# =========================

def is_same_tree(
    p: Optional[TreeNode],
    q: Optional[TreeNode]
) -> bool:


    if not p and not q:

        return True


    stack = [
        (p, q)
    ]


    while stack:


        node1, node2 = stack.pop()


        if (
            node1
            and node2
            and node1.val == node2.val
        ):

            stack.append(
                (
                    node1.left,
                    node2.left
                )
            )

            stack.append(
                (
                    node1.right,
                    node2.right
                )
            )


        else:


            if node1 != node2:

                return False


    return True



def is_same_tree_recursive(
    p: Optional[TreeNode],
    q: Optional[TreeNode]
) -> bool:


    if not p and not q:

        return True


    if not p or not q:

        return False


    if p.val != q.val:

        return False


    return (
        is_same_tree_recursive(
            p.left,
            q.left
        )
        and
        is_same_tree_recursive(
            p.right,
            q.right
        )
    )



# =========================
# 工具函数
# =========================

def build_tree(values):

    if not values:

        return None


    nodes = [

        None if v is None else TreeNode(v)

        for v in values

    ]


    for i in range(len(values)):

        if nodes[i]:

            left = 2 * i + 1

            right = 2 * i + 2


            if left < len(values):

                nodes[i].left = nodes[left]


            if right < len(values):

                nodes[i].right = nodes[right]


    return nodes[0]



def tree_to_list(root):

    if not root:

        return []


    result = []

    queue = [root]


    while queue:


        node = queue.pop(0)


        if node:

            result.append(
                node.val
            )

            queue.append(
                node.left
            )

            queue.append(
                node.right
            )

        else:

            result.append(None)



    while result and result[-1] is None:

        result.pop()


    return result



# =========================
# 随机树生成
# =========================

def generate_random_tree(
    depth=5,
    probability=0.7
):


    if depth == 0:

        return None


    if random.random() > probability:

        return None


    node = TreeNode(
        random.randint(
            -10000,
            10000
        )
    )


    node.left = generate_random_tree(
        depth - 1,
        probability
    )


    node.right = generate_random_tree(
        depth - 1,
        probability
    )


    return node



# =========================
# 测试
# =========================

def test_is_same_tree():


    test_cases = [

        # Example 1

        (
            [1,2,3],
            [1,2,3],
            True
        ),


        # Example 2

        (
            [1,2],
            [1,None,2],
            False
        ),


        # Example 3

        (
            [1,2,1],
            [1,1,2],
            False
        ),


        # 空树

        (
            [],
            [],
            True
        ),


        # 一个为空

        (
            [],
            [1],
            False
        ),


        # 单节点相同

        (
            [5],
            [5],
            True
        ),


        # 单节点不同

        (
            [5],
            [6],
            False
        ),


        # 结构相同值不同

        (
            [1,2,3],
            [1,2,4],
            False
        ),


        # 左右交换

        (
            [1,2,3],
            [1,3,2],
            False
        ),


        # 多层完全相同

        (
            [1,2,3,4,5,6,7],
            [1,2,3,4,5,6,7],
            True
        )

    ]



    methods = [

        is_same_tree,

        is_same_tree_recursive

    ]



    for p_list, q_list, expected in test_cases:


        print(
            "\nTesting:",
            p_list,
            q_list
        )


        results = []


        for method in methods:


            p = build_tree(
                p_list
            )

            q = build_tree(
                q_list
            )


            result = method(
                p,
                q
            )


            print(
                method.__name__,
                "=>",
                result
            )


            results.append(
                result
            )


            assert result == expected



        assert (
            results[0]
            ==
            results[1]
        )



    # =========================
    # 随机测试
    # =========================

    print(
        "\nRandom testing..."
    )


    for _ in range(1000):


        tree1 = generate_random_tree()

        tree2 = generate_random_tree()



        result1 = is_same_tree(
            tree1,
            tree2
        )


        result2 = is_same_tree_recursive(
            tree1,
            tree2
        )


        assert result1 == result2



    # 自比较一定相同

    for _ in range(100):


        tree = generate_random_tree()


        assert is_same_tree(
            tree,
            tree
        )


        assert is_same_tree_recursive(
            tree,
            tree
        )



    print(
        "\nAll same tree tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_is_same_tree()