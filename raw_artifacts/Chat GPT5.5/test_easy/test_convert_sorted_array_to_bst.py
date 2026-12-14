from typing import List, Optional
from collections import deque


# ==========================
# TreeNode定义
# ==========================

class TreeNode:

    def __init__(self, val=0, left=None, right=None):

        self.val = val
        self.left = left
        self.right = right



# ==========================
# 方法1：递归构造BST
# ==========================

def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:

    def construct_tree(nums, start, end):

        if start > end:
            return None

        mid = (start + end) // 2

        node = TreeNode(nums[mid])

        node.left = construct_tree(
            nums,
            start,
            mid - 1
        )

        node.right = construct_tree(
            nums,
            mid + 1,
            end
        )

        return node


    return construct_tree(
        nums,
        0,
        len(nums)-1
    )



# ==========================
# 方法2：迭代构造BST
# ==========================

def sorted_array_to_bst_iterative(nums):

    if not nums:
        return None


    mid = len(nums)//2

    root = TreeNode(nums[mid])

    stack = [
        (
            root,
            0,
            len(nums)-1
        )
    ]


    while stack:

        node, start, end = stack.pop()

        mid = (start + end)//2


        if start < mid:

            left_mid = (start + mid - 1)//2

            node.left = TreeNode(
                nums[left_mid]
            )

            stack.append(
                (
                    node.left,
                    start,
                    mid-1
                )
            )


        if mid < end:

            right_mid = (mid+1+end)//2

            node.right = TreeNode(
                nums[right_mid]
            )

            stack.append(
                (
                    node.right,
                    mid+1,
                    end
                )
            )


    return root



# ==========================
# 二叉树转数组
# ==========================

def tree_to_array(root):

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


    while result and result[-1] is None:

        result.pop()


    return result



# ==========================
# 判断是否平衡
# ==========================

def is_balanced(root):

    def height(node):

        if not node:

            return 0


        left_height = height(node.left)

        right_height = height(node.right)


        if left_height == -1 or right_height == -1:

            return -1


        if abs(left_height-right_height) > 1:

            return -1


        return max(
            left_height,
            right_height
        ) + 1


    return height(root) != -1



# ==========================
# 中序遍历验证BST
# ==========================

def inorder(root):

    result = []


    def dfs(node):

        if not node:
            return

        dfs(node.left)

        result.append(node.val)

        dfs(node.right)


    dfs(root)

    return result



# ==========================
# 测试函数
# ==========================

def run_test(nums):

    print("="*60)

    print("Input:")
    print(nums)


    # 递归版本

    root1 = sorted_array_to_bst(nums)

    arr1 = tree_to_array(root1)


    print("\nRecursive BST:")
    print(arr1)

    print(
        "Balanced:",
        is_balanced(root1)
    )

    print(
        "Inorder:",
        inorder(root1)
    )


    if (
        is_balanced(root1)
        and inorder(root1)==nums
    ):
        print("✅ Recursive Passed")

    else:

        print("❌ Recursive Failed")



    # 迭代版本

    root2 = sorted_array_to_bst_iterative(nums)

    arr2 = tree_to_array(root2)


    print("\nIterative BST:")
    print(arr2)

    print(
        "Balanced:",
        is_balanced(root2)
    )

    print(
        "Inorder:",
        inorder(root2)
    )


    if (
        is_balanced(root2)
        and inorder(root2)==nums
    ):

        print("✅ Iterative Passed")

    else:

        print("❌ Iterative Failed")



# ==========================
# 测试案例
# ==========================

tests = [

    # Example 1
    [
        -10,
        -3,
        0,
        5,
        9
    ],


    # Example 2
    [
        1,
        3
    ],


    # 单节点
    [
        0
    ],


    # 两个节点
    [
        -1,
        1
    ],


    # 奇数长度
    [
        1,
        2,
        3,
        4,
        5,
        6,
        7
    ],


    # 偶数长度
    [
        1,
        2,
        3,
        4,
        5,
        6
    ],


    # 负数数组
    [
        -5,
        -4,
        -3,
        -2,
        -1
    ],


    # 较大数组
    list(range(1,16))

]


# ==========================
# 执行测试
# ==========================

for nums in tests:

    run_test(nums)