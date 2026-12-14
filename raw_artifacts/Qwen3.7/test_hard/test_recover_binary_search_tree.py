import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class TreeNode:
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


# ================= 辅助工具函数 =================
def list_to_tree(lst):
    """将层序遍历的列表转换为二叉树"""
    if not lst:
        return None
    root = TreeNode(lst[0])
    queue = [root]
    i = 1
    while queue and i < len(lst):
        node = queue.pop(0)
        if i < len(lst) and lst[i] is not None:
            node.left = TreeNode(lst[i])
            queue.append(node.left)
        i += 1
        if i < len(lst) and lst[i] is not None:
            node.right = TreeNode(lst[i])
            queue.append(node.right)
        i += 1
    return root


def tree_to_list(root):
    """将二叉树转换为层序遍历的列表（方便断言）"""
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
    # 去除末尾多余的 None
    while result and result[-1] is None:
        result.pop()
    return result


def is_valid_bst(root):
    """验证二叉树是否为合法的 BST"""

    def inorder_check(node, min_val, max_val):
        if not node:
            return True
        if node.val <= min_val or node.val >= max_val:
            return False
        return inorder_check(node.left, min_val, node.val) and inorder_check(
            node.right, node.val, max_val
        )

    return inorder_check(root, float("-inf"), float("inf"))


# ================= 单元测试类 =================
class TestRecoverTree(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: [1,3,null,null,2]"""
        # 原树: 1 是根，3 是左孩子。3 > 1，违反 BST 规则。
        root = list_to_tree([1, 3, None, None, 2])
        self.solution.recoverTree(root)
        # 恢复后应该是 [3,1,null,null,2]
        self.assertEqual(tree_to_list(root), [3, 1, None, None, 2])
        self.assertTrue(is_valid_bst(root))

    def test_example_2(self):
        """测试示例 2: [3,1,4,null,null,2]"""
        # 原树: 3 是根，2 是 4 的左孩子。2 < 3，违反 BST 规则。
        root = list_to_tree([3, 1, 4, None, None, 2])
        self.solution.recoverTree(root)
        # 恢复后应该是 [2,1,4,null,null,3]
        self.assertEqual(tree_to_list(root), [2, 1, 4, None, None, 3])
        self.assertTrue(is_valid_bst(root))

    def test_adjacent_swap(self):
        """测试: 相邻节点被交换 (只产生一次逆序)"""
        # 正常 BST: [2, 1, 3]，交换 1 和 2 得到 [1, 2, 3] -> 错，应该是 [2, 1, 3] 被交换成 [1, 2, 3]?
        # 构造一个相邻交换的树: 正常是 [2,1,3]，交换 1 和 2 变成根为 1，左孩子为 2
        root = list_to_tree([1, 2])
        self.solution.recoverTree(root)
        self.assertEqual(tree_to_list(root), [2, 1])
        self.assertTrue(is_valid_bst(root))

    def test_non_adjacent_swap(self):
        """测试: 非相邻节点被交换 (产生两次逆序)"""
        # 正常 BST: [1,2,3,4,5]，交换 2 和 4
        # 构造错误的树: 根 4，左 2，右 5，2的左1，2的右3
        # 中序遍历: 1, 2, 3, 4, 5 -> 交换 2 和 4 后: 1, 4, 3, 2, 5
        root = list_to_tree([4, 2, 5, 1, 3])
        self.solution.recoverTree(root)
        # 恢复后应该是 [3, 2, 5, 1, 4]
        self.assertEqual(tree_to_list(root), [3, 2, 5, 1, 4])
        self.assertTrue(is_valid_bst(root))

    def test_large_values(self):
        """测试: 包含负数和较大值"""
        # 正常: [-1, -5, 0]，交换 -1 和 0
        root = list_to_tree([0, -5, -1])
        self.solution.recoverTree(root)
        self.assertEqual(tree_to_list(root), [-1, -5, 0])
        self.assertTrue(is_valid_bst(root))


if __name__ == "__main__":
    unittest.main()
