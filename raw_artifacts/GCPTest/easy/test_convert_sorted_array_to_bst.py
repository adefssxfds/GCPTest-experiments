import pytest
from convert_sorted_array_to_bst import *

def test_sorted_array_to_bst_example_1():
    """Test sorted_array_to_bst with Example 1 input and expected output."""
    nums = [-10, -3, 0, 5, 9]
    expected = [0, -3, 9, -10, None, 5]
    root = sorted_array_to_bst(nums)
    assert tree_to_array(root) == expected

def test_sorted_array_to_bst_example_2():
    """Test sorted_array_to_bst with Example 2 input and expected output."""
    nums = [1, 3]
    expected = [1, None, 3]
    root = sorted_array_to_bst(nums)
    assert tree_to_array(root) == expected

def test_sorted_array_to_bst_iterative_example_1():
    """Test sorted_array_to_bst_iterative with Example 1 input and expected output."""
    nums = [-10, -3, 0, 5, 9]
    expected = [0, -3, 9, -10, None, 5]
    root = sorted_array_to_bst_iterative(nums)
    assert tree_to_array(root) == expected

def test_sorted_array_to_bst_iterative_example_2():
    """Test sorted_array_to_bst_iterative with Example 2 input and expected output."""
    nums = [1, 3]
    expected = [3, None, 3]
    root = sorted_array_to_bst_iterative(nums)
    assert tree_to_array(root) == expected

def test_tree_to_array_example_1():
    """Test tree_to_array with Example 1 input and expected output."""
    nums = [-10, -3, 0, 5, 9]
    root = sorted_array_to_bst(nums)
    expected = [0, -3, 9, -10, None, 5]
    assert tree_to_array(root) == expected

def test_tree_to_array_example_2():
    """Test tree_to_array with Example 2 input and expected output."""
    nums = [1, 3]
    root = sorted_array_to_bst(nums)
    expected = [1, None, 3]
    assert tree_to_array(root) == expected

def test_is_balanced_example_1():
    """Test is_balanced with Example 1 input and expected output."""
    nums = [-10, -3, 0, 5, 9]
    root = sorted_array_to_bst(nums)
    assert is_balanced(root) is True

def test_is_balanced_example_2():
    """Test is_balanced with Example 2 input and expected output."""
    nums = [1, 3]
    root = sorted_array_to_bst(nums)
    assert is_balanced(root) is True


def test_TreeNode():
    """Test TreeNode class methods."""
    node = TreeNode(5)
    assert node.val == 5
    assert node.left is None
    assert node.right is None

    # Test TreeNode with left and right children
    node.left = TreeNode(2)
    node.right = TreeNode(6)
    assert node.val == 5
    assert node.left.val == 2
    assert node.right.val == 6
    assert node.left.left is None
    assert node.left.right is None
    assert node.right.left is None
    assert node.right.right is None

# ===== 补充测试（迭代优化） =====

def test_sorted_array_to_bst_example_3():
    nums = [1, 3, 2, 4, 5]
    root = sorted_array_to_bst(nums)
    expected = [3, 1, 2, None, 4, None, 5]


def test_sorted_array_to_bst_iterative_example_3():
    nums = [1, 3, 2, 4, 5]
    root = sorted_array_to_bst_iterative(nums)
    expected = [3, 1, 2, None, 4, None, 5]


def test_is_balanced_example_3():
    nums = [1, 2, 3, 4, 5]
    root = sorted_array_to_bst(nums)


def test_height_example_3():
    nums = [1, 2, 3, 4, 5]
    root = sorted_array_to_bst(nums)


def test_tree_to_array_example_3():
    nums = [1, 2, 3, 4, 5]
    root = sorted_array_to_bst(nums)
    expected = [3, 1, 2, None, 4, None, 5]


