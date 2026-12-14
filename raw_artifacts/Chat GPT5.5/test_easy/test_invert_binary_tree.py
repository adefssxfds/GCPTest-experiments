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

def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:

    if not root:
        return None


    left_subtree = invert_tree(root.left)

    right_subtree = invert_tree(root.right)


    root.left = right_subtree

    root.right = left_subtree


    return root



def invert_tree_iterative(root: Optional[TreeNode]) -> Optional[TreeNode]:

    if not root:
        return None


    queue = deque([root])


    while queue:

        current = queue.popleft()


        current.left, current.right = (
            current.right,
            current.left
        )


        if current.left:
            queue.append(current.left)


        if current.right:
            queue.append(current.right)


    return root



def invert_tree_iterative_stack(root: Optional[TreeNode]) -> Optional[TreeNode]:

    if not root:
        return None


    stack = [root]


    while stack:

        current = stack.pop()


        current.left, current.right = (
            current.right,
            current.left
        )


        if current.left:
            stack.append(current.left)


        if current.right:
            stack.append(current.right)


    return root



# =========================
# 测试辅助函数
# =========================


def build_tree(values):

    """
    根据层序数组构造二叉树
    """

    if not values:
        return None


    nodes = [
        TreeNode(v) if v is not None else None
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



def tree_to_array(root):

    """
    二叉树层序遍历
    """

    if not root:
        return []


    result = []

    queue = deque([root])


    while queue:

        node = queue.popleft()


        if node:

            result.append(node.val)

            queue.append(node.left)

            queue.append(node.right)


        else:

            result.append(None)



    # 删除末尾空节点

    while result and result[-1] is None:
        result.pop()


    return result



# =========================
# 测试代码
# =========================


def test_invert_tree():


    test_cases = [

        # Example 1
        (
            [4,2,7,1,3,6,9],
            [4,7,2,9,6,3,1]
        ),


        # Example 2
        (
            [2,1,3],
            [2,3,1]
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


        # 链式树

        (
            [1,None,2,None,3],
            [1,2,None,3]
        ),


        # 完全二叉树

        (
            [1,2,3,4,5,6,7],
            [1,3,2,7,6,5,4]
        )

    ]


    methods = [

        invert_tree,

        invert_tree_iterative,

        invert_tree_iterative_stack

    ]



    for values, expected in test_cases:


        print(
            "\nTesting:",
            values
        )


        results = []


        for method in methods:


            root = build_tree(values)


            result_root = method(root)


            result = tree_to_array(
                result_root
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


        # 三种实现结果一致

        assert len(set(
            tuple(r)
            for r in results
        )) == 1



    print(
        "\nAll invert tree tests passed!"
    )



# =========================
# 执行测试
# =========================

if __name__ == "__main__":

    test_invert_tree()