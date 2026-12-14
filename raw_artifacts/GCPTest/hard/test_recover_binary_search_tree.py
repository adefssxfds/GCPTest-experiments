import pytest
from recover_binary_search_tree import Solution


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(data):
    if not data:
        return None

    nodes = [None if val is None else TreeNode(val) for val in data]

    for i in range(len(nodes)):
        if nodes[i] is not None:
            left_index = 2 * i + 1
            right_index = 2 * i + 2

            if left_index < len(nodes):
                nodes[i].left = nodes[left_index]
            if right_index < len(nodes):
                nodes[i].right = nodes[right_index]

    return nodes[0]


def inorder_traversal(root):
    result = []
    if root:
        result.extend(inorder_traversal(root.left))
        result.append(root.val)
        result.extend(inorder_traversal(root.right))
    return result


from recover_binary_search_tree import *


def test_recoverTree_example1():
    root = build_tree([1, 3, None, None, 2])
    solution = Solution()
    solution.recoverTree(root)
    assert inorder_traversal(root) == [1, 2, 3]


def test_recoverTree_example2():
    root = build_tree([3, 1, 4, None, None, 2])
    solution = Solution()
    solution.recoverTree(root)
    assert inorder_traversal(root) == [1, 2, 3, 4]


def test_recoverTree_incorrect_structure():
    root = build_tree([3, 2, 4, 1, None, None, 5])
    solution = Solution()
    solution.recoverTree(root)
    assert inorder_traversal(root) == [1, 2, 3, 4, 5]


def test_inorder_example1():
    root = build_tree([1, 3, None, None, 2])
    solution = Solution()
    assert inorder_traversal(root) == [3, 2, 1]


def test_inorder_example2():
    root = build_tree([3, 1, 4, None, None, 2])
    solution = Solution()
    assert inorder_traversal(root) == [1, 3, 2, 4]


def test_inorder_incorrect_structure():
    root = build_tree([3, 2, 4, 1, None, None, 5])
    solution = Solution()
    assert inorder_traversal(root) == [1, 2, 3, 4, 5]


# Run the tests
if __name__ == '__main__':
    pytest.main()
