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

def is_symmetric(root: Optional[TreeNode]) -> bool:

    if not root:
        return True


    def is_mirror(left, right):

        if not left and not right:
            return True


        if not left or not right:
            return False


        return (
            left.val == right.val
            and is_mirror(
                left.left,
                right.right
            )
            and is_mirror(
                left.right,
                right.left
            )
        )


    return is_mirror(
        root.left,
        root.right
    )



def is_symmetric_iterative(root: Optional[TreeNode]) -> bool:

    if not root:
        return True


    queue = [
        root.left,
        root.right
    ]


    while queue:

        left = queue.pop(0)

        right = queue.pop(0)


        if not left and not right:
            continue


        if not left or not right:
            return False


        if left.val != right.val:
            return False


        queue.append(
            left.left
        )

        queue.append(
            right.right
        )

        queue.append(
            left.right
        )

        queue.append(
            right.left
        )


    return True



# =========================
# 测试辅助函数
# =========================

def build_tree(values):

    """
    根据层序数组创建二叉树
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

def test_is_symmetric():


    test_cases = [

        # Example 1
        (
            [
                1,
                2,
                2,
                3,
                4,
                4,
                3
            ],
            True
        ),


        # Example 2

        (
            [
                1,
                2,
                2,
                None,
                3,
                None,
                3
            ],
            False
        ),


        # 空树

        (
            [],
            True
        ),


        # 单节点

        (
            [
                1
            ],
            True
        ),


        # 两层对称

        (
            [
                1,
                2,
                2
            ],
            True
        ),


        # 左右值不同

        (
            [
                1,
                2,
                3
            ],
            False
        ),


        # 结构对称但是值不同

        (
            [
                1,
                2,
                2,
                3,
                4,
                3,
                5
            ],
            False
        ),


        # 左右高度不同

        (
            [
                1,
                2,
                2,
                3,
                None,
                None,
                3
            ],
            False
        ),


        # 深度对称树

        (
            [
                1,
                2,
                2,
                3,
                4,
                4,
                3,
                5,
                6,
                6,
                5
            ],
            True
        )

    ]



    methods = [

        is_symmetric,

        is_symmetric_iterative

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



        # 两个实现结果一致

        assert len(
            set(results)
        ) == 1



    # =========================
    # 大规模对称树测试
    # =========================

    print(
        "\nTesting large symmetric tree..."
    )


    root = TreeNode(0)


    current_left = root

    current_right = root


    # 构造深度100的镜像链

    for i in range(1, 100):

        current_left.left = TreeNode(i)

        current_right.right = TreeNode(i)


        current_left = current_left.left

        current_right = current_right.right



    assert is_symmetric(root)

    assert is_symmetric_iterative(root)



    print(
        "\nAll symmetric tree tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_is_symmetric()