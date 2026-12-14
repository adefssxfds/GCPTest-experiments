from typing import Optional


# ==========================
# 二叉树节点定义
# ==========================

class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right



# ==========================
# Solution代码
# ==========================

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



# ==========================
# 测试辅助函数
# ==========================

def build_tree(values):
    """
    根据层序数组构造二叉树

    例如:
    [1,3,None,None,2]

          1
         /
        3
         \
          2
    """

    if not values:
        return None


    nodes = [
        TreeNode(v) if v is not None else None
        for v in values
    ]


    index = 1

    for node in nodes:

        if node:

            if index < len(nodes):
                node.left = nodes[index]
                index += 1


            if index < len(nodes):
                node.right = nodes[index]
                index += 1


    return nodes[0]



def inorder_traversal(root):

    result = []

    def dfs(node):

        if not node:
            return

        dfs(node.left)
        result.append(node.val)
        dfs(node.right)


    dfs(root)

    return result



def level_order(root):

    """
    输出层序结果，方便查看恢复结果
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


    while result and result[-1] is None:
        result.pop()


    return result



# ==========================
# 测试代码
# ==========================

def test_recoverTree():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "input": [1,3,None,None,2],
            "expected": [3,1,None,None,2]
        },


        # Example 2
        {
            "input": [3,1,4,None,None,2],
            "expected": [2,1,4,None,None,3]
        },


        # 交换根节点和叶子节点
        {
            "input": [3,2,1],
            "expected": [1,2,3]
        },


        # 完全BST交换两个节点
        #
        #       4
        #      / \
        #     2   6
        #    / \ / \
        #   1 5 3 7
        #
        # 交换5和3
        {
            "input": [4,2,6,1,5,3,7],
            "expected_inorder": [1,2,3,4,5,6,7]
        },


        # 交换最大值和最小值
        {
            "input": [5,3,8,1,4,6,7],
            "expected_inorder": [1,3,4,5,6,7,8]
        }

    ]


    for case in test_cases:


        root = build_tree(case["input"])


        print("\nBefore:")
        print(level_order(root))


        solution.recoverTree(root)


        print("After:")
        print(level_order(root))


        # 验证BST性质
        inorder = inorder_traversal(root)

        print("Inorder:")
        print(inorder)


        if "expected" in case:

            assert (
                level_order(root) == case["expected"]
            ), (
                f"Failed!\n"
                f"Expected: {case['expected']}\n"
                f"Got: {level_order(root)}"
            )


        if "expected_inorder" in case:

            assert (
                inorder == case["expected_inorder"]
            ), (
                f"BST recovery failed!\n"
                f"Expected inorder: {case['expected_inorder']}\n"
                f"Got: {inorder}"
            )



    print("\nAll tests passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":
    test_recoverTree()