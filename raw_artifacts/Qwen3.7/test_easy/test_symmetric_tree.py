import unittest
from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_symmetric(root: Optional[TreeNode]) -> bool:
    """
    递归解法：判断两棵子树是否互为镜像
    时间复杂度: O(n)
    空间复杂度: O(h)，h为树的高度（递归栈）
    """
    if not root:
        return True
    
    def is_mirror(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
        if not left and not right:
            return True
        if not left or not right:
            return False
        
        return (left.val == right.val and 
                is_mirror(left.left, right.right) and 
                is_mirror(left.right, right.left))
    
    return is_mirror(root.left, root.right)


def is_symmetric_iterative(root: Optional[TreeNode]) -> bool:
    """
    迭代解法：使用队列模拟递归
    时间复杂度: O(n)
    空间复杂度: O(w)，w为树的最大宽度
    """
    if not root:
        return True
    
    queue = [root.left, root.right]
    
    while queue:
        left = queue.pop(0)
        right = queue.pop(0)
        
        if not left and not right:
            continue
        if not left or not right:
            return False
        if left.val != right.val:
            return False
        
        queue.append(left.left)
        queue.append(right.right)
        queue.append(left.right)
        queue.append(right.left)
    
    return True


def build_tree_from_list(vals: List[Optional[int]]) -> Optional[TreeNode]:
    """
    从层序遍历列表构建二叉树
    例如: [1,2,2,3,4,4,3] -> 对称二叉树
    """
    if not vals or vals[0] is None:
        return None
    
    root = TreeNode(vals[0])
    queue = deque([root])
    i = 1
    
    while queue and i < len(vals):
        node = queue.popleft()
        
        # 左子节点
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        
        # 右子节点
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    
    return root


class TestIsSymmetric(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(层序遍历列表, 期望输出, 说明)"""
        self.test_cases = [
            # (vals, expected, description)
            ([1, 2, 2, 3, 4, 4, 3], True, "题目示例1：完全对称"),
            ([1, 2, 2, None, 3, None, 3], False, "题目示例2：不对称"),
            ([1], True, "单节点树"),
            ([1, 2, 2], True, "根节点 + 两个相同子节点"),
            ([1, 2, 3], False, "根节点 + 两个不同子节点"),
            ([1, 2, 2, 2, None, 2], False, "不对称：一边多一个节点"),
            ([1, 2, 2, None, 2, 2, None], True, "对称：两边各有一个右/左子节点"),
            ([1, 2, 2, 3, None, None, 3], True, "对称：两边各有一个左/右子节点"),
            ([1, 2, 2, 3, 3, 3, 3], True, "对称：两边结构完全相同"),
            ([1, 2, 2, 3, 4, 5, 3], False, "不对称：中间值不同"),
            ([1, 2, 2, None, None, None, 3], False, "不对称：一边为空另一边不为空"),
            ([1, 2, 2, 3, None, None, 3, 4, None, None, 4], True, "三层对称"),
            ([1, 2, 2, 3, 4, 4, 3, 5, 6, 7, 8, 8, 7, 6, 5], True, "四层完全对称"),
            ([1, 2, 2, 3, 4, 4, 3, 5, None, None, 6, 6, None, None, 5], True, "四层对称（有None）"),
            ([1, 2, 2, 3, 4, 4, 3, 5, None, None, 6, 7, None, None, 5], False, "四层不对称"),
            ([1, 2], False, "只有左子节点"),
            ([1, None, 2], False, "只有右子节点"),
            ([1, 2, 2, 3, 3, None, None], True, "对称：叶子节点在同一层"),
            ([1, 2, 2, None, 3, 3, None], False, "不对称：3的位置不对"),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for vals, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, vals=vals, description=description):
                root = build_tree_from_list(vals)
                result = method(root)
                self.assertEqual(
                    result, expected,
                    f"vals={vals} ({description})，期望 {expected}，实际 {result}"
                )
    
    def test_is_symmetric_recursive(self):
        """测试递归解法"""
        self._run_test_for_method(is_symmetric)
    
    def test_is_symmetric_iterative(self):
        """测试迭代解法"""
        self._run_test_for_method(is_symmetric_iterative)
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有用例输出一致"""
        for vals, expected, description in self.test_cases:
            with self.subTest(vals=vals, description=description):
                root = build_tree_from_list(vals)
                result1 = is_symmetric(root)
                result2 = is_symmetric_iterative(root)
                self.assertEqual(result1, result2, f"两种方法结果不一致: vals={vals}")
                self.assertEqual(result1, expected)
    
    def test_example_1(self):
        """测试题目示例1"""
        root = build_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        self.assertTrue(is_symmetric(root))
        self.assertTrue(is_symmetric_iterative(root))
    
    def test_example_2(self):
        """测试题目示例2"""
        root = build_tree_from_list([1, 2, 2, None, 3, None, 3])
        self.assertFalse(is_symmetric(root))
        self.assertFalse(is_symmetric_iterative(root))
    
    def test_single_node(self):
        """测试单节点"""
        root = TreeNode(1)
        self.assertTrue(is_symmetric(root))
        self.assertTrue(is_symmetric_iterative(root))
    
    def test_empty_tree(self):
        """测试空树"""
        self.assertTrue(is_symmetric(None))
        self.assertTrue(is_symmetric_iterative(None))
    
    def test_perfectly_symmetric_tree(self):
        """测试完美对称树"""
        #       1
        #      / \
        #     2   2
        #    / \ / \
        #   3  4 4  3
        root = TreeNode(1)
        root.left = TreeNode(2, TreeNode(3), TreeNode(4))
        root.right = TreeNode(2, TreeNode(4), TreeNode(3))
        
        self.assertTrue(is_symmetric(root))
        self.assertTrue(is_symmetric_iterative(root))
    
    def test_asymmetric_tree(self):
        """测试不对称树"""
        #       1
        #      / \
        #     2   2
        #      \   \
        #       3   3
        root = TreeNode(1)
        root.left = TreeNode(2, None, TreeNode(3))
        root.right = TreeNode(2, None, TreeNode(3))
        
        self.assertFalse(is_symmetric(root))
        self.assertFalse(is_symmetric_iterative(root))
    
    def test_mirror_structure_but_different_values(self):
        """测试结构对称但值不同的情况"""
        #       1
        #      / \
        #     2   2
        #    /     \
        #   3       4
        root = TreeNode(1)
        root.left = TreeNode(2, TreeNode(3), None)
        root.right = TreeNode(2, None, TreeNode(4))
        
        self.assertFalse(is_symmetric(root))
        self.assertFalse(is_symmetric_iterative(root))
    
    def test_deep_symmetric_tree(self):
        """测试深度较大的对称树"""
        # 构建一个深度为5的对称树
        #           1
        #         /   \
        #        2     2
        #       / \   / \
        #      3   4 4   3
        #     /         \
        #    5           5
        root = TreeNode(1)
        root.left = TreeNode(2, TreeNode(3, TreeNode(5)), TreeNode(4))
        root.right = TreeNode(2, TreeNode(4), TreeNode(3, None, TreeNode(5)))
        
        self.assertTrue(is_symmetric(root))
        self.assertTrue(is_symmetric_iterative(root))
    
    def test_deep_asymmetric_tree(self):
        """测试深度较大的不对称树"""
        #           1
        #         /   \
        #        2     2
        #       /       \
        #      3         3
        #     /           \
        #    4             4
        root = TreeNode(1)
        root.left = TreeNode(2, TreeNode(3, TreeNode(4)), None)
        root.right = TreeNode(2, None, TreeNode(3, None, TreeNode(4)))
        
        self.assertFalse(is_symmetric(root))
        self.assertFalse(is_symmetric_iterative(root))
    
    def test_values_at_boundary(self):
        """测试边界值 -100 和 100"""
        #       0
        #      / \
        #    -100 100
        #    /     \
        #   100    -100
        root = TreeNode(0)
        root.left = TreeNode(-100, TreeNode(100), None)
        root.right = TreeNode(100, None, TreeNode(-100))
        
        self.assertTrue(is_symmetric(root))
        self.assertTrue(is_symmetric_iterative(root))
    
    def test_large_symmetric_tree_performance(self):
        """测试大树性能"""
        import time
        
        # 构建一个较大的对称树（深度10，约2^10-1个节点）
        def build_balanced_tree(depth, val=1):
            if depth == 0:
                return None
            node = TreeNode(val)
            node.left = build_balanced_tree(depth - 1, val + 1)
            node.right = build_balanced_tree(depth - 1, val + 1)
            return node
        
        root = build_balanced_tree(10)
        
        # 测试递归解法
        start = time.time()
        result1 = is_symmetric(root)
        time1 = time.time() - start
        self.assertTrue(result1)
        self.assertLess(time1, 1.0)
        
        # 测试迭代解法
        start = time.time()
        result2 = is_symmetric_iterative(root)
        time2 = time.time() - start
        self.assertTrue(result2)
        self.assertLess(time2, 1.0)
    
    def test_is_mirror_helper_function(self):
        """测试辅助函数 is_mirror 的逻辑"""
        # 两个空节点是镜像
        self.assertTrue(is_symmetric(None))
        
        # 两个相同值的叶子节点是镜像
        left = TreeNode(1)
        right = TreeNode(1)
        root = TreeNode(0, left, right)
        self.assertTrue(is_symmetric(root))
        
        # 两个不同值的叶子节点不是镜像
        left = TreeNode(1)
        right = TreeNode(2)
        root = TreeNode(0, left, right)
        self.assertFalse(is_symmetric(root))


if __name__ == "__main__":
    unittest.main(verbosity=2)