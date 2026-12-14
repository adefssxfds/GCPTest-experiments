from typing import Optional
from collections import deque


# =========================
# TreeNode 定义
# =========================

class TreeNode:

    def __init__(
        self,
        val: int = 0,
        left: Optional['TreeNode'] = None,
        right: Optional['TreeNode'] = None
    ):
        self.val = val
        self.left = left
        self.right = right



# =========================
# 被测试函数
# =========================

def max_depth(root: Optional[TreeNode]) -> int:

    if not root:
        return 0


    left_depth = max_depth(
        root.left
    )

    right_depth = max_depth(
        root.right
    )


    return 1 + max(
        left_depth,
        right_depth
    )



def max_depth_iterative(root: Optional[TreeNode]) -> int:

    if not root:
        return 0


    queue = deque([root])

    depth = 0


    while queue:

        depth += 1

        level_size = len(queue)


        for _ in range(level_size):

            node = queue.popleft()


            if node.left:
                queue.append(node.left)


            if node.right:
                queue.append(node.right)


    return depth



def max_depth_dfs_stack(root: Optional[TreeNode]) -> int:

    if not root:
        return 0


    stack = [
        (root, 1)
    ]

    max_depth_found = 0


    while stack:

        node, current_depth = stack.pop()


        max_depth_found = max(
            max_depth_found,
            current_depth
        )


        if node.right:
            stack.append(
                (
                    node.right,
                    current_depth + 1
                )
            )


        if node.left:
            stack.append(
                (
                    node.left,
                    current_depth + 1
                )
            )


    return max_depth_found



# =========================
# 测试辅助函数
# =========================


def build_tree(values):

    """
    根据层序数组构造二叉树
    None表示空节点
    """

    if not values:
        return None


    nodes = [

        TreeNode(v)
        if v is not None
        else None

        for v in values
    ]


    index = 1


    for node in nodes:

        if node:

            if index < len(nodes):

                node.left = nodes[index]

                index += 1


            if index < len(nodes):

                node.right = nodes[index]

                index += 1


    return nodes[0]



# =========================
# 测试代码
# =========================

def test_max_depth():


    test_cases = [

        # Example 1
        (
            [
                3,
                9,
                20,
                None,
                None,
                15,
                7
            ],
            3
        ),


        # Example 2

        (
            [
                1,
                None,
                2
            ],
            2
        ),


        # 空树

        (
            [],
            0
        ),


        # 单节点

        (
            [1],
            1
        ),


        # 完全二叉树

        (
            [
                1,
                2,
                3,
                4,
                5,
                6,
                7
            ],
            3
        ),


        # 左链树

        (
            [
                1,
                2,
                None,
                3,
                None,
                4
            ],
            4
        ),


        # 右链树

        (
            [
                1,
                None,
                2,
                None,
                3,
                None,
                4
            ],
            4
        )

    ]



    methods = [

        max_depth,

        max_depth_iterative,

        max_depth_dfs_stack

    ]



    for values, expected in test_cases:


        print(
            "\nTesting:",
            values
        )


        results = []


        for method in methods:


            root = build_tree(values)


            result = method(root)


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


        # 三种实现结果一致

        assert len(set(results)) == 1



    # =========================
    # 大规模测试
    # =========================

    print(
        "\nTesting large tree..."
    )


    # 构造深度为100的链式树

    root = TreeNode(0)

    current = root


    for i in range(1, 100):

        current.right = TreeNode(i)

        current = current.right



    for method in methods:

        result = method(root)

        print(
            method.__name__,
            "depth=",
            result
        )


        assert result == 100



    print(
        "\nAll max depth tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_max_depth()