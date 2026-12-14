from typing import Optional
from collections import deque


# =========================
# TreeNode 定义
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

def min_depth(root: Optional[TreeNode]) -> int:

    if not root:
        return 0


    queue = deque(
        [(root, 1)]
    )


    while queue:

        node, depth = queue.popleft()


        if not node.left and not node.right:
            return depth


        if node.left:
            queue.append(
                (
                    node.left,
                    depth + 1
                )
            )


        if node.right:
            queue.append(
                (
                    node.right,
                    depth + 1
                )
            )


    return 0



def min_depth_recursive(root: Optional[TreeNode]) -> int:

    if not root:
        return 0


    if not root.left:

        return (
            min_depth_recursive(root.right)
            + 1
        )


    if not root.right:

        return (
            min_depth_recursive(root.left)
            + 1
        )


    return min(
        min_depth_recursive(root.left),
        min_depth_recursive(root.right)
    ) + 1



def min_depth_iterative_dfs(root: Optional[TreeNode]) -> int:

    if not root:
        return 0


    stack = [
        (root, 1)
    ]

    min_depth_found = float('inf')


    while stack:

        node, depth = stack.pop()


        if node:

            if not node.left and not node.right:

                min_depth_found = min(
                    min_depth_found,
                    depth
                )


            else:

                if node.left:

                    stack.append(
                        (
                            node.left,
                            depth + 1
                        )
                    )


                if node.right:

                    stack.append(
                        (
                            node.right,
                            depth + 1
                        )
                    )


    return (
        min_depth_found
        if min_depth_found != float('inf')
        else 0
    )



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

def test_min_depth():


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
            2
        ),


        # Example 2
        (
            [
                2,
                None,
                3,
                None,
                4,
                None,
                5,
                None,
                6
            ],
            5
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


        # 根节点只有左孩子

        (
            [
                1,
                2
            ],
            2
        ),


        # 根节点只有右孩子

        (
            [
                1,
                None,
                2
            ],
            2
        ),


        # 最短路径在右侧

        (
            [
                1,
                2,
                3,
                4,
                5,
                None,
                6
            ],
            3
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
        )

    ]



    methods = [

        min_depth,

        min_depth_recursive,

        min_depth_iterative_dfs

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

        assert len(
            set(results)
        ) == 1



    # =========================
    # 大规模链式树测试
    # =========================

    print(
        "\nTesting large tree..."
    )


    root = TreeNode(1)

    current = root


    # 创建深度1000的右链

    for i in range(2, 1001):

        current.right = TreeNode(i)

        current = current.right



    for method in methods:

        result = method(root)

        print(
            method.__name__,
            "=>",
            result
        )


        assert result == 1000



    print(
        "\nAll min depth tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_min_depth()