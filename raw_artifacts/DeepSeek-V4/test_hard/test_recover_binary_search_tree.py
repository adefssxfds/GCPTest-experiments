import unittest


# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):
    def recoverTree(self, root):
        first, second, prev = None, None, None

        def inorder(root):
            nonlocal first, second, prev
            if root:
                inorder(root.left)
                if prev is not None and root.val < prev.val:
                    if first is None:
                        first = prev
                    second = root
                prev = root
                inorder(root.right)

        inorder(root)
        if first and second:
            first.val, second.val = second.val, first.val
        return root


# Helper functions for testing
def create_tree_from_list(values):
    """Create a binary tree from a list representation (level order)"""
    if not values:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1

    while queue and i < len(values):
        node = queue.pop(0)

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


def tree_to_list(root):
    """Convert binary tree to list representation (level order)"""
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


def is_valid_bst(root, min_val=float("-inf"), max_val=float("inf")):
    """Check if a binary tree is a valid BST"""
    if not root:
        return True

    if root.val <= min_val or root.val >= max_val:
        return False

    return is_valid_bst(root.left, min_val, root.val) and is_valid_bst(
        root.right, root.val, max_val
    )


def inorder_traversal(root):
    """Get inorder traversal of BST"""
    result = []

    def inorder(node):
        if node:
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)

    inorder(root)
    return result


class TestRecoverTree(unittest.TestCase):
    def test_example1(self):
        """测试示例1: [1,3,null,null,2] -> [3,1,null,null,2]"""
        solution = Solution()
        root = create_tree_from_list([1, 3, None, None, 2])
        solution.recoverTree(root)

        # 验证修复后的BST
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3])

        # 验证树结构
        result_list = tree_to_list(root)
        expected = [3, 1, None, None, 2]
        self.assertEqual(result_list, expected)

    def test_example2(self):
        """测试示例2: [3,1,4,null,null,2] -> [2,1,4,null,null,3]"""
        solution = Solution()
        root = create_tree_from_list([3, 1, 4, None, None, 2])
        solution.recoverTree(root)

        # 验证修复后的BST
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4])

        # 验证树结构
        result_list = tree_to_list(root)
        expected = [2, 1, 4, None, None, 3]
        self.assertEqual(result_list, expected)

    def test_adjacent_swapped_nodes(self):
        """测试相邻节点被交换的情况"""
        solution = Solution()
        # 创建BST: [2,1,3] 交换1和2 -> [1,2,3] (实际上在示例中已经是正确的)
        root = create_tree_from_list([2, 1, 3])
        # 交换1和2，使得root变成1, left变成2
        root.val, root.left.val = root.left.val, root.val
        # 此时树为 [1,2,3]，不是有效的BST
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3])

    def test_non_adjacent_swapped_nodes(self):
        """测试非相邻节点被交换的情况"""
        solution = Solution()
        # 创建BST: [2,1,4,3] 已经是有效的
        root = create_tree_from_list([2, 1, 4, None, None, 3])
        # 交换2和3，使得树无效
        root.val, root.right.left.val = root.right.left.val, root.val
        # 此时树为 [3,1,4,2] 或类似
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4])

    def test_swapped_root_and_leaf(self):
        """测试根节点和叶子节点被交换"""
        solution = Solution()
        # 创建BST: [4,2,6,1,3,5,7]
        root = create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # 交换4和1
        root.val, root.left.left.val = root.left.left.val, root.val
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4, 5, 6, 7])

    def test_swapped_leaf_nodes(self):
        """测试两个叶子节点被交换"""
        solution = Solution()
        # 创建BST: [4,2,6,1,3,5,7]
        root = create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # 交换1和7
        root.left.left.val, root.right.right.val = (
            root.right.right.val,
            root.left.left.val,
        )
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4, 5, 6, 7])

    def test_swapped_middle_nodes(self):
        """测试中间节点被交换"""
        solution = Solution()
        # 创建BST: [4,2,6,1,3,5,7]
        root = create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # 交换3和5
        root.left.right.val, root.right.left.val = (
            root.right.left.val,
            root.left.right.val,
        )
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4, 5, 6, 7])

    def test_complex_tree(self):
        """测试复杂树"""
        solution = Solution()
        # 创建一个更复杂的BST
        root = create_tree_from_list([5, 3, 7, 2, 4, 6, 8, 1])
        # 交换4和6
        root.left.right.val, root.right.left.val = (
            root.right.left.val,
            root.left.right.val,
        )
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4, 5, 6, 7, 8])

    def test_minimum_nodes(self):
        """测试最小节点数（2个节点）"""
        solution = Solution()
        root = create_tree_from_list([2, 1])
        # 交换2和1
        root.val, root.left.val = root.left.val, root.val
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2])

    def test_large_values(self):
        """测试大数值"""
        solution = Solution()
        root = create_tree_from_list([2**31 - 1, 0, 2**31 - 2])
        # 交换根和左子节点
        root.val, root.left.val = root.left.val, root.val
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [0, 2**31 - 2, 2**31 - 1])

    def test_negative_values(self):
        """测试负数值"""
        solution = Solution()
        root = create_tree_from_list([-5, -10, 0, -15, -7])
        # 交换-10和-7
        root.left.val, root.left.right.val = root.left.right.val, root.left.val
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [-15, -10, -7, -5, 0])

    def test_swapped_nodes_at_different_depths(self):
        """测试不同深度的节点被交换"""
        solution = Solution()
        root = create_tree_from_list([10, 5, 15, 3, 7, 12, 18, 1])
        # 交换5和15
        root.left.val, root.right.val = root.right.val, root.left.val
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 3, 5, 7, 10, 12, 15, 18])

    def test_unbalanced_tree(self):
        """测试不平衡树"""
        solution = Solution()
        root = create_tree_from_list([4, 2, None, 1, 3])
        # 交换2和3
        root.left.val, root.left.right.val = root.left.right.val, root.left.val
        self.assertFalse(is_valid_bst(root))

        solution.recoverTree(root)
        self.assertTrue(is_valid_bst(root))
        self.assertEqual(inorder_traversal(root), [1, 2, 3, 4])

    def test_tree_with_duplicate_values(self):
        """测试包含重复值（虽然BST不应该有重复，但测试鲁棒性）"""
        solution = Solution()
        root = create_tree_from_list([2, 1, 3, 1])
        # 这种情况可能不是有效的BST，但我们的算法应该能处理
        # 这里只测试不会崩溃
        try:
            solution.recoverTree(root)
            # 即使不是有效的BST，也要确保函数执行完成
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"recoverTree raised an exception: {e}")

    def test_full_tree_with_all_swapped(self):
        """测试完全二叉树中交换两个节点"""
        solution = Solution()
        root = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        # 这个树本身不是BST，但交换两个节点后可能变成BST
        # 实际上这不是有效的BST，但算法应该不会崩溃
        try:
            solution.recoverTree(root)
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"recoverTree raised an exception: {e}")

    def test_inorder_traversal_after_recovery(self):
        """测试恢复后的中序遍历是排序的"""
        solution = Solution()
        for _ in range(10):  # 运行多次测试
            # 创建一个BST
            root = create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
            # 随机交换两个节点（这里手动选择）
            root.val, root.right.right.val = root.right.right.val, root.val
            self.assertFalse(is_valid_bst(root))

            solution.recoverTree(root)
            inorder = inorder_traversal(root)
            self.assertEqual(inorder, sorted(inorder))


if __name__ == "__main__":
    unittest.main()
