import unittest
from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """
    迭代法（使用栈）
    时间复杂度: O(n)
    空间复杂度: O(n) - 栈空间
    """
    if not p and not q:
        return True
    
    stack = [(p, q)]
    
    while stack:
        node1, node2 = stack.pop()
        
        if node1 and node2 and node1.val == node2.val:
            stack.append((node1.left, node2.left))
            stack.append((node1.right, node2.right))
        else:
            if node1 != node2:  # One is None, other is not
                return False
    
    return True


def is_same_tree_recursive(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """
    递归法
    时间复杂度: O(n)
    空间复杂度: O(n) - 递归栈
    """
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False
    
    return (is_same_tree_recursive(p.left, q.left) and 
            is_same_tree_recursive(p.right, q.right))


def array_to_tree(arr: List[Optional[int]]) -> Optional[TreeNode]:
    """
    将层序遍历数组转换为二叉树
    例如: [1,2,3,None,4] -> TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3))
    """
    if not arr or arr[0] is None:
        return None
    
    root = TreeNode(arr[0])
    queue = [root]
    i = 1
    
    while queue and i < len(arr):
        node = queue.pop(0)
        
        # 左子节点
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            queue.append(node.left)
        i += 1
        
        # 右子节点
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            queue.append(node.right)
        i += 1
    
    return root


class TestIsSameTree(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(树p数组, 树q数组, 期望结果, 说明)"""
        self.test_cases = [
            # (p, q, expected, description)
            ([1, 2, 3], [1, 2, 3], True, "题目示例1 - 完全相同"),
            ([1, 2], [1, None, 2], False, "题目示例2 - 结构不同"),
            ([1, 2, 1], [1, 1, 2], False, "题目示例3 - 结构相同但值不同"),
            ([], [], True, "两棵空树"),
            ([1], [1], True, "单个节点相同"),
            ([1], [2], False, "单个节点值不同"),
            ([1, None, 2], [1, None, 2], True, "右斜树相同"),
            ([1, 2, None], [1, 2, None], True, "左斜树相同"),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], True, "完全二叉树相同"),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 6], False, "完全二叉树仅叶节点不同"),
            ([1, None, 2, None, 3], [1, None, 2, None, 3], True, "链状右斜树相同"),
            ([1, None, 2, None, 3], [1, 2, None, 3, None], False, "链状结构不同"),
            ([1, 2, 3], [1, 2], False, "一个树是另一个的子树"),
            ([1, 2, 3, None, None, 4], [1, 2, 3, None, None, 4], True, "含None的深层结构"),
            ([-1, -2, -3], [-1, -2, -3], True, "负数值相同"),
            ([-1, -2, -3], [-1, -2, 3], False, "负数与正数不同"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], True, "较大树相同"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 11], False, "较大树仅末节点不同"),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for arr_p, arr_q, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, p=arr_p, q=arr_q, description=description):
                tree_p = array_to_tree(arr_p)
                tree_q = array_to_tree(arr_q)
                result = method(tree_p, tree_q)
                self.assertEqual(
                    result, expected,
                    f"p={arr_p}, q={arr_q} ({description})，期望 {expected}，实际 {result}"
                )
    
    def test_is_same_tree_iterative(self):
        """测试迭代法"""
        self._run_test_for_method(is_same_tree)
    
    def test_is_same_tree_recursive(self):
        """测试递归法"""
        self._run_test_for_method(is_same_tree_recursive)
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有用例输出一致"""
        for arr_p, arr_q, expected, description in self.test_cases:
            with self.subTest(p=arr_p, q=arr_q, description=description):
                tree_p = array_to_tree(arr_p)
                tree_q = array_to_tree(arr_q)
                result_iter = is_same_tree(tree_p, tree_q)
                result_recur = is_same_tree_recursive(tree_p, tree_q)
                self.assertEqual(result_iter, result_recur)
                self.assertEqual(result_iter, expected)
    
    def test_both_none(self):
        """测试两棵树都为None"""
        self.assertTrue(is_same_tree(None, None))
        self.assertTrue(is_same_tree_recursive(None, None))
    
    def test_one_none_one_not(self):
        """测试一棵树为None，另一棵不为None"""
        tree = TreeNode(1)
        self.assertFalse(is_same_tree(None, tree))
        self.assertFalse(is_same_tree(tree, None))
        self.assertFalse(is_same_tree_recursive(None, tree))
        self.assertFalse(is_same_tree_recursive(tree, None))
    
    def test_symmetric_but_not_same(self):
        """测试对称但不同的树"""
        #     1           1
        #    / \         / \
        #   2   3       3   2
        p = TreeNode(1, TreeNode(2), TreeNode(3))
        q = TreeNode(1, TreeNode(3), TreeNode(2))
        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))
    
    def test_same_values_different_structure(self):
        """测试值相同但结构不同"""
        #     1           1
        #    /             \
        #   2               2
        p = TreeNode(1, TreeNode(2), None)
        q = TreeNode(1, None, TreeNode(2))
        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))
    
    def test_deep_recursion(self):
        """测试深度较大的树（验证递归不会栈溢出）"""
        # 构造深度为100的右斜树
        arr = list(range(100))
        p = array_to_tree(arr)
        q = array_to_tree(arr)
        self.assertTrue(is_same_tree_recursive(p, q))
        
        # 构造两棵深度为100但最后一个节点不同的树
        arr_q = list(range(100))
        arr_q[-1] = -1
        q_diff = array_to_tree(arr_q)
        self.assertFalse(is_same_tree_recursive(p, q_diff))
    
    def test_large_tree_performance(self):
        """性能测试：构造较大的树"""
        import time
        
        # 构造一个满二叉树（深度7，127个节点）
        arr = list(range(127))
        p = array_to_tree(arr)
        q = array_to_tree(arr)
        
        methods = [is_same_tree, is_same_tree_recursive]
        
        for method in methods:
            with self.subTest(method=method.__name__):
                start = time.time()
                result = method(p, q)
                elapsed = time.time() - start
                self.assertTrue(result)
                self.assertLess(elapsed, 0.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)