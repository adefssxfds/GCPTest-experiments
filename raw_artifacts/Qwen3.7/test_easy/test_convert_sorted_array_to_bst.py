import unittest
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    """
    递归解法：每次选择中间元素作为根节点
    时间复杂度: O(n)
    空间复杂度: O(log n) - 递归栈深度
    """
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
    """
    迭代解法：使用栈模拟递归过程
    时间复杂度: O(n)
    空间复杂度: O(log n) - 栈空间
    """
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
    """
    将二叉树转换为层序遍历数组表示（用于测试输出验证）
    """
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
    """
    检查二叉树是否高度平衡
    """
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
    """
    验证二叉树是否为有效的BST（中序遍历应严格递增）
    """
    def inorder(node, values):
        if node:
            inorder(node.left, values)
            values.append(node.val)
            inorder(node.right, values)
    
    values = []
    inorder(root, values)
    return all(values[i] < values[i + 1] for i in range(len(values) - 1)) if len(values) > 1 else True


def get_tree_height(root: Optional[TreeNode]) -> int:
    """获取树的高度（用于验证平衡性）"""
    if not root:
        return 0
    return 1 + max(get_tree_height(root.left), get_tree_height(root.right))


class TestSortedArrayToBST(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例"""
        self.test_cases = [
            # (输入数组, 期望包含的元素, 描述)
            ([-10, -3, 0, 5, 9], [-10, -3, 0, 5, 9], "题目示例1：奇数长度数组"),
            ([1, 3], [1, 3], "题目示例2：偶数长度数组"),
            ([0], [0], "单元素数组"),
            ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], "偶数长度数组"),
            ([-5, -3, -1, 0, 1, 3, 5], [-5, -3, -1, 0, 1, 3, 5], "包含负数的数组"),
            ([1, 2, 3, 4, 5, 6, 7, 8], [1, 2, 3, 4, 5, 6, 7, 8], "2的幂次长度数组"),
            ([-10, -9, -8, -7, -6, -5, -4, -3, -2, -1], 
             [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1], "全负数数组"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
             [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "较大数组"),
        ]
    
    def _verify_bst_properties(self, root: Optional[TreeNode], expected_values: List[int]):
        """验证BST的所有性质"""
        # 1. 验证树不为空（除非输入为空）
        if expected_values:
            self.assertIsNotNone(root, "树不应为空")
        
        # 2. 验证所有元素都存在且数量正确
        values = []
        def collect_values(node):
            if node:
                collect_values(node.left)
                values.append(node.val)
                collect_values(node.right)
        
        collect_values(root)
        self.assertEqual(sorted(values), sorted(expected_values),
                        f"树中元素与期望不符。期望: {expected_values}, 实际: {values}")
        
        # 3. 验证是有效的BST（中序遍历严格递增）
        self.assertTrue(is_valid_bst(root), "构造的树不是有效的BST")
        
        # 4. 验证高度平衡
        self.assertTrue(is_balanced(root), "构造的树不是高度平衡的")
        
        # 5. 验证树的高度在合理范围内（log2(n) <= height <= log2(n)+1）
        if expected_values:
            n = len(expected_values)
            height = get_tree_height(root)
            import math
            min_height = int(math.log2(n)) + 1
            max_height = min_height + 1
            self.assertLessEqual(height, max_height,
                               f"树高度 {height} 超出合理范围（期望 <= {max_height}）")
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for nums, expected_values, description in self.test_cases:
            with self.subTest(method=method.__name__, nums=nums, description=description):
                root = method(nums)
                self._verify_bst_properties(root, expected_values)
    
    def test_recursive_solution(self):
        """测试递归解法"""
        self._run_test_for_method(sorted_array_to_bst)
    
    def test_iterative_solution(self):
        """测试迭代解法"""
        self._run_test_for_method(sorted_array_to_bst_iterative)
    
    def test_both_methods_consistency(self):
        """验证两种方法对相同输入产生的树具有相同的性质"""
        for nums, expected_values, description in self.test_cases:
            with self.subTest(nums=nums, description=description):
                root1 = sorted_array_to_bst(nums)
                root2 = sorted_array_to_bst_iterative(nums)
                
                # 两种方法都应产生有效的BST
                self.assertTrue(is_valid_bst(root1))
                self.assertTrue(is_valid_bst(root2))
                
                # 两种方法都应产生平衡树
                self.assertTrue(is_balanced(root1))
                self.assertTrue(is_balanced(root2))
                
                # 两种方法都应包含所有元素
                values1, values2 = [], []
                def collect(node, vals):
                    if node:
                        collect(node.left, vals)
                        vals.append(node.val)
                        collect(node.right, vals)
                
                collect(root1, values1)
                collect(root2, values2)
                
                self.assertEqual(sorted(values1), sorted(expected_values))
                self.assertEqual(sorted(values2), sorted(expected_values))
    
    def test_example_1(self):
        """测试题目示例1"""
        nums = [-10, -3, 0, 5, 9]
        root = sorted_array_to_bst(nums)
        
        # 验证BST性质
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))
        
        # 验证包含所有元素
        array_repr = tree_to_array(root)
        self.assertIn(0, array_repr)  # 中间元素应为根节点
        self.assertEqual(set(array_repr) - {None}, set(nums))
    
    def test_example_2(self):
        """测试题目示例2"""
        nums = [1, 3]
        root = sorted_array_to_bst(nums)
        
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))
        
        array_repr = tree_to_array(root)
        self.assertEqual(set(array_repr) - {None}, set(nums))
    
    def test_single_element(self):
        """测试单元素数组"""
        nums = [42]
        root = sorted_array_to_bst(nums)
        
        self.assertIsNotNone(root)
        self.assertEqual(root.val, 42)
        self.assertIsNone(root.left)
        self.assertIsNone(root.right)
        self.assertTrue(is_balanced(root))
    
    def test_two_elements(self):
        """测试两元素数组"""
        nums = [1, 2]
        root = sorted_array_to_bst(nums)
        
        self.assertIsNotNone(root)
        self.assertIn(root.val, [1, 2])
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))
    
    def test_three_elements(self):
        """测试三元素数组——中间元素必须为根"""
        nums = [1, 2, 3]
        root = sorted_array_to_bst(nums)
        
        self.assertEqual(root.val, 2)  # 中间元素为根
        self.assertEqual(root.left.val, 1)
        self.assertEqual(root.right.val, 3)
        self.assertTrue(is_balanced(root))
    
    def test_empty_array(self):
        """测试空数组（虽然题目约束n>=1，但函数应能处理）"""
        nums = []
        root = sorted_array_to_bst(nums)
        self.assertIsNone(root)
        
        root_iter = sorted_array_to_bst_iterative(nums)
        self.assertIsNone(root_iter)
    
    def test_large_array_performance(self):
        """测试大数组的性能和正确性"""
        nums = list(range(1, 1001))  # 1000个元素
        root = sorted_array_to_bst(nums)
        
        self.assertTrue(is_valid_bst(root))
        self.assertTrue(is_balanced(root))
        
        # 验证高度合理
        height = get_tree_height(root)
        import math
        self.assertLessEqual(height, math.log2(1000) + 2)
    
    def test_bst_property_verification(self):
        """详细验证BST性质：左子树 < 根 < 右子树"""
        nums = [-10, -3, 0, 5, 9]
        root = sorted_array_to_bst(nums)
        
        def verify_bst(node, min_val=float('-inf'), max_val=float('inf')):
            if not node:
                return True
            if not (min_val < node.val < max_val):
                return False
            return (verify_bst(node.left, min_val, node.val) and
                   verify_bst(node.right, node.val, max_val))
        
        self.assertTrue(verify_bst(root))
    
    def test_all_elements_used(self):
        """验证所有输入元素都被使用"""
        nums = [1, 2, 3, 4, 5]
        root = sorted_array_to_bst(nums)
        
        values = []
        def inorder(node):
            if node:
                inorder(node.left)
                values.append(node.val)
                inorder(node.right)
        
        inorder(root)
        self.assertEqual(values, nums)  # 中序遍历应等于原数组
    
    def test_balanced_property_detail(self):
        """详细验证平衡性质"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        root = sorted_array_to_bst(nums)
        
        def check_balance(node):
            if not node:
                return 0
            left_h = check_balance(node.left)
            right_h = check_balance(node.right)
            self.assertLessEqual(abs(left_h - right_h), 1,
                               f"节点 {node.val} 的左右子树高度差超过1")
            return max(left_h, right_h) + 1
        
        check_balance(root)
    
    def test_root_is_middle_element(self):
        """验证根节点是数组的中间元素"""
        # 奇数长度
        nums1 = [1, 2, 3, 4, 5]
        root1 = sorted_array_to_bst(nums1)
        self.assertEqual(root1.val, 3)  # nums1[2]
        
        # 偶数长度
        nums2 = [1, 2, 3, 4, 5, 6]
        root2 = sorted_array_to_bst(nums2)
        self.assertEqual(root2.val, 3)  # nums2[2] (向下取整)
    
    def test_no_duplicate_elements(self):
        """验证树中没有重复元素"""
        nums = [1, 2, 3, 4, 5]
        root = sorted_array_to_bst(nums)
        
        values = []
        def collect(node):
            if node:
                collect(node.left)
                values.append(node.val)
                collect(node.right)
        
        collect(root)
        self.assertEqual(len(values), len(set(values)))  # 无重复
    
    def test_strictly_increasing_order(self):
        """验证BST的中序遍历严格递增"""
        nums = [-5, -2, 0, 3, 7, 9, 11]
        root = sorted_array_to_bst(nums)
        
        values = []
        def inorder(node):
            if node:
                inorder(node.left)
                values.append(node.val)
                inorder(node.right)
        
        inorder(root)
        for i in range(len(values) - 1):
            self.assertLess(values[i], values[i + 1])


if __name__ == "__main__":
    unittest.main(verbosity=2)