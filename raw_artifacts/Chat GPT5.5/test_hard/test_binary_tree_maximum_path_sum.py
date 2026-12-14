from typing import Optional
from collections import deque


# ==========================
# 二叉树节点
# ==========================

class TreeNode:

    def __init__(self, val=0, left=None, right=None):

        self.val = val
        self.left = left
        self.right = right



# ==========================
# 方法1：函数版本
# ==========================

def max_path_sum(root: Optional[TreeNode]) -> int:

    max_sum = float('-inf')

    def max_path_helper(node):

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



# ==========================
# 方法2：Solution类版本
# ==========================

class Solution:

    def __init__(self):

        self.max_sum = float('-inf')


    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.max_sum = float('-inf')

        self._dfs(root)

        return self.max_sum


    def _dfs(self, node):

        if not node:
            return 0


        left_gain = max(0, self._dfs(node.left))

        right_gain = max(0, self._dfs(node.right))


        path_sum = node.val + left_gain + right_gain

        self.max_sum = max(
            self.max_sum,
            path_sum
        )


        return node.val + max(
            left_gain,
            right_gain
        )



# ==========================
# 根据数组构造二叉树
# 层序遍历
# ==========================

def build_tree(values):

    if not values:
        return None


    root = TreeNode(values[0])

    queue = deque([root])

    index = 1


    while queue and index < len(values):

        node = queue.popleft()


        # 左节点

        if values[index] is not None:

            node.left = TreeNode(values[index])
            queue.append(node.left)

        index += 1


        # 右节点

        if index < len(values) and values[index] is not None:

            node.right = TreeNode(values[index])
            queue.append(node.right)

        index += 1


    return root



# ==========================
# 测试函数
# ==========================

def run_test(tree_list, expected):

    root = build_tree(tree_list)


    result1 = max_path_sum(root)


    root2 = build_tree(tree_list)

    solution = Solution()

    result2 = solution.maxPathSum(root2)


    print("=" * 60)

    print("Input:", tree_list)

    print("Expected:", expected)

    print("Function Output:", result1)

    print("Class Output:", result2)


    if result1 == expected:

        print("✅ max_path_sum Passed")

    else:

        print("❌ max_path_sum Failed")


    if result2 == expected:

        print("✅ Solution.maxPathSum Passed")

    else:

        print("❌ Solution.maxPathSum Failed")



# ==========================
# 测试案例
# ==========================

tests = [

    # Example 1
    (
        [1,2,3],
        6
    ),


    # Example 2
    (
        [-10,9,20,None,None,15,7],
        42
    ),


    # 单节点
    (
        [5],
        5
    ),


    # 全负数
    (
        [-3,-2,-1],
        -1
    ),


    # 最大路径不经过root
    (
        [1,2,3,4,5],
        11
    ),


    # 链状树
    (
        [1,2,None,3,None,4],
        10
    ),


    # 负节点不应该加入路径
    (
        [10,-20,30],
        40
    ),


    # 完全二叉树
    (
        [1,2,3,4,5,6,7],
        18
    ),


    # 复杂情况
    (
        [-2, -1],
        -1
    ),


    # 大量负数
    (
        [-10,-20,-30,-40,-50],
        -10
    )

]


# ==========================
# 执行测试
# ==========================

for tree, answer in tests:

    run_test(
        tree,
        answer
    )