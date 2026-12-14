import unittest
from typing import Optional, List
from collections import deque


# TreeNode 定义
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 辅助函数：将列表（层序遍历）转换为二叉树
def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
    """从层序遍历列表创建二叉树"""
    if not values:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        # 处理左子节点
        if i < len(values):
            if values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1

        # 处理右子节点
        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1

    return root


# 辅助函数：将二叉树转换为列表（层序遍历）
def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """将二叉树转换为层序遍历列表"""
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

    # 移除末尾的 None
    while result and result[-1] is None:
        result.pop()

    return result


# 这里复制您提供的所有实现函数
def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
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
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False

    return is_same_tree_recursive(p.left, q.left) and is_same_tree_recursive(
        p.right, q.right
    )


class TestSameTree(unittest.TestCase):
    """测试判断两棵二叉树是否相同"""

    def test_example_1(self):
        """测试示例1: [1,2,3] 和 [1,2,3] -> True"""
        p = create_tree_from_list([1, 2, 3])
        q = create_tree_from_list([1, 2, 3])

        self.assertTrue(is_same_tree(p, q))
        self.assertTrue(is_same_tree_recursive(p, q))

    def test_example_2(self):
        """测试示例2: [1,2] 和 [1,null,2] -> False"""
        p = create_tree_from_list([1, 2])
        q = create_tree_from_list([1, None, 2])

        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

    def test_example_3(self):
        """测试示例3: [1,2,1] 和 [1,1,2] -> False"""
        p = create_tree_from_list([1, 2, 1])
        q = create_tree_from_list([1, 1, 2])

        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

    def test_both_empty(self):
        """测试两棵树都为空 -> True"""
        p = None
        q = None

        self.assertTrue(is_same_tree(p, q))
        self.assertTrue(is_same_tree_recursive(p, q))

    def test_one_empty(self):
        """测试一棵树为空，另一棵不为空 -> False"""
        p = create_tree_from_list([1])
        q = None

        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

        p = None
        q = create_tree_from_list([1])

        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

    def test_single_node(self):
        """测试单节点树"""
        test_cases = [
            ([1], [1], True),
            ([1], [2], False),
            ([0], [0], True),
            ([-10], [-10], True),
            ([10000], [10000], True),
        ]

        for p_vals, q_vals, expected in test_cases:
            with self.subTest(p=p_vals, q=q_vals):
                p = create_tree_from_list(p_vals)
                q = create_tree_from_list(q_vals)

                self.assertEqual(is_same_tree(p, q), expected)
                self.assertEqual(is_same_tree_recursive(p, q), expected)

    def test_complete_trees(self):
        """测试完全二叉树"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7], True),
            ([1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 8], False),
            ([1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, None], False),
        ]

        for p_vals, q_vals, expected in test_cases:
            with self.subTest(p=p_vals, q=q_vals):
                p = create_tree_from_list(p_vals)
                q = create_tree_from_list(q_vals)

                self.assertEqual(is_same_tree(p, q), expected)
                self.assertEqual(is_same_tree_recursive(p, q), expected)

    def test_unbalanced_trees(self):
        """测试不平衡二叉树"""
        test_cases = [
            ([1, None, 2], [1, None, 2], True),
            ([1, None, 2], [1, 2, None], False),
            ([1, 2, None, 3], [1, 2, None, 3], True),
            ([1, 2, None, 3], [1, 2, None, 4], False),
            ([1, None, 2, None, 3], [1, None, 2, None, 3], True),
        ]

        for p_vals, q_vals, expected in test_cases:
            with self.subTest(p=p_vals, q=q_vals):
                p = create_tree_from_list(p_vals)
                q = create_tree_from_list(q_vals)

                self.assertEqual(is_same_tree(p, q), expected)
                self.assertEqual(is_same_tree_recursive(p, q), expected)

    def test_different_structures(self):
        """测试结构不同但值相同的树"""
        test_cases = [
            ([1, 2], [1, None, 2], False),
            ([1, 2, 3], [1, 2, None, 3], False),
            ([1, 2, None, 3], [1, 2, 3], False),
            ([1, None, 2, 3], [1, 2, None, 3], False),
        ]

        for p_vals, q_vals, expected in test_cases:
            with self.subTest(p=p_vals, q=q_vals):
                p = create_tree_from_list(p_vals)
                q = create_tree_from_list(q_vals)

                self.assertEqual(is_same_tree(p, q), expected)
                self.assertEqual(is_same_tree_recursive(p, q), expected)

    def test_max_nodes(self):
        """测试最大节点数（100个节点）"""
        # 创建两个相同的完全二叉树（100个节点）
        values = list(range(1, 101))
        p = create_tree_from_list(values)
        q = create_tree_from_list(values)

        self.assertTrue(is_same_tree(p, q))
        self.assertTrue(is_same_tree_recursive(p, q))

        # 修改一个节点的值
        # 找到最后一个节点并修改
        def find_last_node(root):
            queue = deque([root])
            last = None
            while queue:
                last = queue.popleft()
                if last.left:
                    queue.append(last.left)
                if last.right:
                    queue.append(last.right)
            return last

        last_node_p = find_last_node(p)
        last_node_q = find_last_node(q)
        last_node_q.val = 9999  # 修改最后一个节点的值

        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

    def test_negative_values(self):
        """测试负值节点"""
        test_cases = [
            ([-1, -2, -3], [-1, -2, -3], True),
            ([-1, -2, -3], [-1, -2, -4], False),
            ([-10000, -5000, 0], [-10000, -5000, 0], True),
            ([0, -1, None], [0, -1, None], True),
            ([0, -1, None], [0, None, -1], False),
        ]

        for p_vals, q_vals, expected in test_cases:
            with self.subTest(p=p_vals, q=q_vals):
                p = create_tree_from_list(p_vals)
                q = create_tree_from_list(q_vals)

                self.assertEqual(is_same_tree(p, q), expected)
                self.assertEqual(is_same_tree_recursive(p, q), expected)

    def test_all_implementations_consistent(self):
        """测试所有实现的一致性"""
        import random

        test_cases = [
            ([1, 2, 3], [1, 2, 3]),
            ([1, 2, 3], [1, 2, 4]),
            ([1, None, 2], [1, None, 2]),
            ([1, 2, None, 3], [1, 2, None, 3]),
            ([], []),
            ([1], [1]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
            ([1, 2, 3, None, None, 4, 5], [1, 2, 3, None, None, 4, 5]),
        ]

        # 生成随机测试用例
        for _ in range(10):
            # 生成随机树
            def generate_random_tree(depth, max_depth=5):
                if depth > max_depth or random.random() < 0.3:
                    return None
                node = TreeNode(random.randint(-100, 100))
                node.left = generate_random_tree(depth + 1, max_depth)
                node.right = generate_random_tree(depth + 1, max_depth)
                return node

            p = generate_random_tree(0)
            q = generate_random_tree(0)
            # 确保两棵树相同或不同
            if random.random() < 0.5:
                q = p  # 相同
            else:
                # 修改一个节点
                q = generate_random_tree(0)

            test_cases.append((tree_to_list(p), tree_to_list(q)))

        for p_vals, q_vals in test_cases:
            with self.subTest(p=p_vals, q=q_vals):
                p = create_tree_from_list(p_vals) if p_vals else None
                q = create_tree_from_list(q_vals) if q_vals else None

                result_iter = is_same_tree(p, q)
                result_rec = is_same_tree_recursive(p, q)

                self.assertEqual(result_iter, result_rec)

    def test_deep_tree(self):
        """测试深层树"""

        # 构建一个深度为100的树（只有左子节点）
        def create_deep_tree(depth):
            if depth == 0:
                return None
            root = TreeNode(1)
            current = root
            for _ in range(depth - 1):
                current.left = TreeNode(1)
                current = current.left
            return root

        p = create_deep_tree(50)
        q = create_deep_tree(50)

        self.assertTrue(is_same_tree(p, q))
        self.assertTrue(is_same_tree_recursive(p, q))

        q = create_deep_tree(51)
        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

    def test_symmetric_trees(self):
        """测试对称树（结构相同但值不同）"""
        # 两棵树结构相同但值不同
        p = create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        q = create_tree_from_list([1, 2, 2, 3, 4, 4, 5])  # 最后一个值不同

        self.assertFalse(is_same_tree(p, q))
        self.assertFalse(is_same_tree_recursive(p, q))

        # 相同的对称树
        q = create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        self.assertTrue(is_same_tree(p, q))
        self.assertTrue(is_same_tree_recursive(p, q))


class TestHelperFunctions(unittest.TestCase):
    """测试辅助函数"""

    def test_create_tree_from_list(self):
        """测试从列表创建树"""
        # 空列表
        self.assertIsNone(create_tree_from_list([]))

        # 单节点
        root = create_tree_from_list([1])
        self.assertEqual(root.val, 1)
        self.assertIsNone(root.left)
        self.assertIsNone(root.right)

        # 完全二叉树
        root = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        self.assertEqual(root.val, 1)
        self.assertEqual(root.left.val, 2)
        self.assertEqual(root.right.val, 3)
        self.assertEqual(root.left.left.val, 4)
        self.assertEqual(root.left.right.val, 5)
        self.assertEqual(root.right.left.val, 6)
        self.assertEqual(root.right.right.val, 7)

        # 带 None 的树
        root = create_tree_from_list([1, None, 2])
        self.assertEqual(root.val, 1)
        self.assertIsNone(root.left)
        self.assertEqual(root.right.val, 2)

    def test_tree_to_list(self):
        """测试树转列表"""
        # 空树
        self.assertEqual(tree_to_list(None), [])

        # 单节点
        root = TreeNode(1)
        self.assertEqual(tree_to_list(root), [1])

        # 完全二叉树
        root = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        self.assertEqual(tree_to_list(root), [1, 2, 3, 4, 5, 6, 7])

        # 带 None 的树
        root = create_tree_from_list([1, None, 2])
        self.assertEqual(tree_to_list(root), [1, None, 2])

    def test_create_and_convert_roundtrip(self):
        """测试创建和转换的往返一致性"""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, None, 2],
            [1, 2, 3],
            [1, 2, 3, 4, 5, 6, 7],
            [1, 2, None, 3],
            [1, None, 2, None, 3],
            [1, 2, 3, None, None, 4, 5],
            [1, 2, 3, 4, None, None, 5],
        ]

        for values in test_cases:
            with self.subTest(values=values):
                root = create_tree_from_list(values)
                result = tree_to_list(root)
                self.assertEqual(result, values)

    def test_negative_values_in_helpers(self):
        """测试辅助函数处理负值"""
        values = [-1, -2, -3, -4, -5]
        root = create_tree_from_list(values)
        result = tree_to_list(root)
        self.assertEqual(result, values)

        values = [-10000, None, -5000]
        root = create_tree_from_list(values)
        result = tree_to_list(root)
        self.assertEqual(result, values)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
