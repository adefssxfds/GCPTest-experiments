import unittest
from typing import Optional


# ================= 你的原始代码部分 =================
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 解法 1: 函数式闭包写法
def max_path_sum(root: Optional[TreeNode]) -> int:
    max_sum = float("-inf")

    def max_path_helper(node: Optional[TreeNode]) -> int:
        nonlocal max_sum

        if not node:
            return 0
        left_max = max(0, max_path_helper(node.left))
        right_max = max(0, max_path_helper(node.right))
        current_max = node.val + left_max + right_max
        max_sum = max(max_sum, current_max)
        return node.val + max(left_max, right_max)

    max_path_helper(root)
    return max_sum


# 解法 2: 面向对象写法
class Solution:
    def __init__(self):
        self.max_sum = float("-inf")

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float("-inf")
        self._dfs(root)
        return self.max_sum

    def _dfs(self, node: Optional[TreeNode]) -> int:
        if not node:
            return 0
        left_gain = max(0, self._dfs(node.left))
        right_gain = max(0, self._dfs(node.right))
        path_sum = node.val + left_gain + right_gain
        self.max_sum = max(self.max_sum, path_sum)
        return node.val + max(left_gain, right_gain)


# ================================================


# ================= 辅助工具函数 =================
def build_tree(values, index=0):
    """
    将 LeetCode 格式的列表转换为二叉树对象
    例如: [1,2,3,null,null,15,7]
    """
    if index >= len(values) or values[index] is None:
        return None
    root = TreeNode(values[index])
    root.left = build_tree(values, 2 * index + 1)
    root.right = build_tree(values, 2 * index + 2)
    return root


# ================= 测试代码部分 =================
class TestMaxPathSum(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_examples(self):
        """测试题目中的示例 1 和示例 2"""
        # Example 1: [1,2,3] -> 2 -> 1 -> 3 = 6
        root1 = build_tree([1, 2, 3])
        self.assertEqual(max_path_sum(root1), 6)
        self.assertEqual(self.solution.maxPathSum(root1), 6)

        # Example 2: [-10,9,20,null,null,15,7] -> 15 -> 20 -> 7 = 42
        root2 = build_tree([-10, 9, 20, None, None, 15, 7])
        self.assertEqual(max_path_sum(root2), 42)
        self.assertEqual(self.solution.maxPathSum(root2), 42)

    def test_single_node(self):
        """测试只有一个节点的情况"""
        root = build_tree([5])
        self.assertEqual(max_path_sum(root), 5)
        self.assertEqual(self.solution.maxPathSum(root), 5)

    def test_all_negative_nodes(self):
        """测试全负数节点的情况（必须选择绝对值最小的那个负数）"""
        # 树: [-3, -5, -2]
        # 最大路径和应该是 -2（单节点），而不是 -3 + -2 = -5
        root = build_tree([-3, -5, -2])
        self.assertEqual(max_path_sum(root), -2)
        self.assertEqual(self.solution.maxPathSum(root), -2)

    def test_straight_line(self):
        """测试单链状树（只有左子树或只有右子树）"""
        # 树: [1, 2, None, 3]  -> 1 -> 2 -> 3 = 6
        root = build_tree([1, 2, None, 3])
        self.assertEqual(max_path_sum(root), 6)
        self.assertEqual(self.solution.maxPathSum(root), 6)

    def test_negative_and_positive_mix(self):
        """测试正负数混合，负数子树应被舍弃（取 max(0, ...)）"""
        # 树: [10, -5, 10]
        # 左子树 -5 是负贡献，路径应为 10 -> 10 = 20
        root = build_tree([10, -5, 10])
        self.assertEqual(max_path_sum(root), 20)
        self.assertEqual(self.solution.maxPathSum(root), 20)


if __name__ == "__main__":
    unittest.main(verbosity=2)
