import unittest
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    def construct_tree(nums: List[int], start: int, end: int) -> Optional[TreeNode]:
        """Helper function to recursively construct BST."""
        if start > end:
            return None
        mid = (start + end) // 2
        node = TreeNode(nums[mid])

        if start == end:
            return node
        node.left = construct_tree(nums, start, mid - 1)
        node.right = construct_tree(nums, mid + 1, end)

        return node

    return construct_tree(nums, 0, len(nums) - 1)


def sorted_array_to_bst_iterative(nums: List[int]) -> Optional[TreeNode]:
    if not nums:
        return None
    mid = len(nums) // 2
    root = TreeNode(nums[mid])
    stack = [(root, 0, len(nums) - 1)]

    while stack:
        node, start, end = stack.pop()
        mid = (start + end) // 2
        if start < mid:
            left_mid = (start + mid - 1) // 2
            node.left = TreeNode(nums[left_mid])
            stack.append((node.left, start, mid - 1))
        if mid < end:
            right_mid = (mid + 1 + end) // 2
            node.right = TreeNode(nums[right_mid])
            stack.append((node.right, mid + 1, end))

    return root


def tree_to_array(root: Optional[TreeNode]) -> List[Optional[int]]:
    """将二叉树转换为层序遍历数组（用于测试比较）"""
    if not root:
        return []

    result = []
    queue = [root]

    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    return result


def is_balanced(root: Optional[TreeNode]) -> bool:
    """检查二叉树是否高度平衡"""

    def height(node):
        if not node:
            return 0

        left_height = height(node.left)
        right_height = height(node.right)

        if left_height == -1 or right_height == -1:
            return -1

        if abs(left_height - right_height) > 1:
            return -1

        return max(left_height, right_height) + 1

    return height(root) != -1


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """验证是否为有效的二叉搜索树"""

    def validate(node, min_val, max_val):
        if not node:
            return True

        if not (min_val < node.val < max_val):
            return False

        return validate(node.left, min_val, node.val) and validate(
            node.right, node.val, max_val
        )

    return validate(root, float("-inf"), float("inf"))


def tree_height(root: Optional[TreeNode]) -> int:
    """计算树的高度"""
    if not root:
        return 0
    return max(tree_height(root.left), tree_height(root.right)) + 1


class TestSortedArrayToBST(unittest.TestCase):
    """测试将排序数组转换为高度平衡二叉搜索树"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1
        nums = [-10, -3, 0, 5, 9]
        root1 = sorted_array_to_bst(nums)

        # 验证是BST
        self.assertTrue(is_valid_bst(root1))
        # 验证是平衡的
        self.assertTrue(is_balanced(root1))

        # 验证树的高度 (对于5个元素，高度应该为3)
        self.assertEqual(tree_height(root1), 3)

        # Example 2
        nums = [1, 3]
        root2 = sorted_array_to_bst(nums)

        self.assertTrue(is_valid_bst(root2))
        self.assertTrue(is_balanced(root2))
        self.assertEqual(tree_height(root2), 2)

        # 验证迭代版本
        root2_iter = sorted_array_to_bst_iterative(nums)
        self.assertTrue(is_valid_bst(root2_iter))
        self.assertTrue(is_balanced(root2_iter))

    def test_single_element(self):
        """测试单个元素"""
        nums = [5]

        root = sorted_array_to_bst(nums)
        self.assertEqual(tree_to_array(root), [5])
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))
        self.assertEqual(tree_height(root), 1)

        root_iter = sorted_array_to_bst_iterative(nums)
        self.assertEqual(tree_to_array(root_iter), [5])

    def test_two_elements(self):
        """测试两个元素"""
        nums = [1, 2]

        root = sorted_array_to_bst(nums)
        # 可能的输出：[1, None, 2] 或 [2, 1]
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))
        self.assertEqual(tree_height(root), 2)

        root_iter = sorted_array_to_bst_iterative(nums)
        self.assertTrue(is_valid_bst(root_iter))
        self.assertTrue(is_balanced(root_iter))

    def test_even_length_arrays(self):
        """测试偶数长度的数组"""
        test_cases = [[1, 2, 3, 4], [1, 2, 3, 4, 5, 6], [-10, -5, 0, 5, 10, 15]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                root = sorted_array_to_bst(nums)
                self.assertTrue(is_valid_bst(root))
                self.assertTrue(is_balanced(root))

                root_iter = sorted_array_to_bst_iterative(nums)
                self.assertTrue(is_valid_bst(root_iter))
                self.assertTrue(is_balanced(root_iter))

    def test_odd_length_arrays(self):
        """测试奇数长度的数组"""
        test_cases = [[1, 2, 3], [1, 2, 3, 4, 5], [-10, -5, 0, 5, 10, 15, 20]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                root = sorted_array_to_bst(nums)
                self.assertTrue(is_valid_bst(root))
                self.assertTrue(is_balanced(root))

                root_iter = sorted_array_to_bst_iterative(nums)
                self.assertTrue(is_valid_bst(root_iter))
                self.assertTrue(is_balanced(root_iter))

    def test_negative_numbers(self):
        """测试负数"""
        nums = [-5, -3, -1, 0, 2, 4]

        root = sorted_array_to_bst(nums)
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))

        # 验证中序遍历应该返回排序后的数组
        inorder_result = self._inorder_traversal(root)
        self.assertEqual(inorder_result, nums)

    def test_large_values(self):
        """测试大值"""
        nums = [-10000, 0, 10000]

        root = sorted_array_to_bst(nums)
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))

        root_iter = sorted_array_to_bst_iterative(nums)
        self.assertTrue(is_valid_bst(root_iter))
        self.assertTrue(is_balanced(root_iter))

    def test_recursive_vs_iterative(self):
        """测试递归和迭代版本的一致性"""
        test_cases = [
            [1, 2, 3, 4, 5],
            [-10, -3, 0, 5, 9],
            [1, 3, 5, 7, 9, 11, 13],
            [i for i in range(1, 11)],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                root_rec = sorted_array_to_bst(nums)
                root_iter = sorted_array_to_bst_iterative(nums)

                # 两个版本都应该是有效的BST且平衡
                self.assertTrue(is_valid_bst(root_rec))
                self.assertTrue(is_balanced(root_rec))
                self.assertTrue(is_valid_bst(root_iter))
                self.assertTrue(is_balanced(root_iter))

                # 中序遍历应该相同（都是排序数组）
                inorder_rec = self._inorder_traversal(root_rec)
                inorder_iter = self._inorder_traversal(root_iter)
                self.assertEqual(inorder_rec, nums)
                self.assertEqual(inorder_iter, nums)

    def test_balance_property(self):
        """测试平衡性质：所有节点的子树高度差不超过1"""
        nums = list(range(1, 100))  # 1到99

        root = sorted_array_to_bst(nums)
        self.assertTrue(is_balanced(root))

        # 验证每个节点都平衡
        self._check_node_balance(root)

    def test_max_constraint(self):
        """测试最大约束条件 n=10^4"""
        nums = list(range(1, 10001))

        import time

        start = time.time()
        root = sorted_array_to_bst(nums)
        end = time.time()

        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))

        # 对于10^4个元素，高度应该在14左右（2^14=16384）
        height = tree_height(root)
        self.assertLessEqual(height, 15)
        self.assertGreaterEqual(height, 13)

        # 应该在合理时间内完成
        self.assertLess(end - start, 0.1)

    def test_empty_array(self):
        """测试空数组（虽然约束说至少1个元素）"""
        nums = []
        root = sorted_array_to_bst(nums)
        self.assertIsNone(root)

        root_iter = sorted_array_to_bst_iterative(nums)
        self.assertIsNone(root_iter)

    def test_duplicate_values(self):
        """测试重复值（虽然约束说严格递增）"""
        nums = [1, 2, 2, 3]
        root = sorted_array_to_bst(nums)
        # 由于有重复值，BST可能不满足严格递增
        # 但如果是有效的BST，左子树 < 根 < 右子树

        # 检查是否平衡
        self.assertTrue(is_balanced(root))

    def _inorder_traversal(self, root: Optional[TreeNode]) -> List[int]:
        """中序遍历（用于验证BST）"""
        result = []

        def inorder(node):
            if not node:
                return
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)

        inorder(root)
        return result

    def _check_node_balance(self, root: Optional[TreeNode]) -> None:
        """检查每个节点的平衡性"""
        if not root:
            return

        left_height = tree_height(root.left)
        right_height = tree_height(root.right)

        self.assertLessEqual(abs(left_height - right_height), 1)

        self._check_node_balance(root.left)
        self._check_node_balance(root.right)


class TestHelperFunctions(unittest.TestCase):
    """测试辅助函数"""

    def test_tree_to_array(self):
        """测试二叉树转数组"""
        # 构建一个简单的树
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)

        result = tree_to_array(root)
        self.assertEqual(result, [1, 2, 3])

        # 构建不平衡树
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)

        result = tree_to_array(root)
        self.assertEqual(result, [1, None, 2, None, 3])

    def test_is_balanced(self):
        """测试平衡检查函数"""
        # 平衡树
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        self.assertTrue(is_balanced(root))

        # 不平衡树
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        self.assertFalse(is_balanced(root))

    def test_is_valid_bst(self):
        """测试BST验证函数"""
        # 有效的BST
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        self.assertTrue(is_valid_bst(root))

        # 无效的BST
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        self.assertFalse(is_valid_bst(root))


if __name__ == "__main__":
    unittest.main(verbosity=2)
