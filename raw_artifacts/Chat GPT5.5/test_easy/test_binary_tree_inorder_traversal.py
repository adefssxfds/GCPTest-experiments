from typing import List, Optional


# Definition for a binary tree node.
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


# 递归方法
def inorder_traversal(root: Optional[TreeNode]) -> List[int]:
    result = []

    def helper(node):
        if not node:
            return

        helper(node.left)
        result.append(node.val)
        helper(node.right)

    helper(root)
    return result


# 迭代栈方法
def inorder_traversal_iterative(root: Optional[TreeNode]) -> List[int]:
    result = []
    stack = []
    current = root

    while stack or current:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        result.append(current.val)
        current = current.right

    return result


# Morris 遍历
def inorder_traversal_morris(root: Optional[TreeNode]) -> List[int]:
    result = []
    current = root

    while current:
        if not current.left:
            result.append(current.val)
            current = current.right
        else:
            predecessor = current.left

            while predecessor.right and predecessor.right != current:
                predecessor = predecessor.right

            if not predecessor.right:
                predecessor.right = current
                current = current.left
            else:
                predecessor.right = None
                result.append(current.val)
                current = current.right

    return result


# 显式模拟递归栈
def inorder_traversal_iterative_simple(root: Optional[TreeNode]) -> List[int]:
    if not root:
        return []

    result = []
    stack = [(root, False)]

    while stack:
        node, processed = stack.pop()

        if processed:
            result.append(node.val)
        else:
            if node.right:
                stack.append((node.right, False))

            stack.append((node, True))

            if node.left:
                stack.append((node.left, False))

    return result


# =======================
# 测试辅助函数
# =======================

def build_tree(values):
    """
    根据层序数组构造二叉树
    例如:
    [1,None,2,3]
        1
         \
          2
         /
        3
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


# =======================
# 测试代码
# =======================

def test_inorder_traversal():

    test_cases = [
        (
            [1, None, 2, 3],
            [1, 3, 2]
        ),
        (
            [],
            []
        ),
        (
            [1],
            [1]
        ),
        (
            [4, 2, 6, 1, 3, 5, 7],
            [1, 2, 3, 4, 5, 6, 7]
        ),
        (
            [5, 3, 8, None, 4],
            [3, 4, 5, 8]
        )
    ]


    methods = [
        inorder_traversal,
        inorder_traversal_iterative,
        inorder_traversal_morris,
        inorder_traversal_iterative_simple
    ]


    for values, expected in test_cases:

        root = build_tree(values)

        for method in methods:
            result = method(root)

            print(
                f"{method.__name__}: "
                f"input={values}, "
                f"output={result}"
            )

            assert result == expected, (
                f"{method.__name__} failed! "
                f"Expected {expected}, got {result}"
            )


    print("\nAll tests passed!")


# 运行测试
if __name__ == "__main__":
    test_inorder_traversal()