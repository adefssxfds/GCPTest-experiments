import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Codec:
    def serialize(self, root):
        def preorder(root):
            if root:
                seralizeTree.append(str(root.val) + ",")
                preorder(root.left)
                preorder(root.right)
            else:
                seralizeTree.append("#,")

        seralizeTree = []
        preorder(root)
        return "".join(seralizeTree)

    def deserialize(self, data):
        def buildTree(preorder):
            value = preorder.pop(0)
            if value == "#":
                return None

            node = TreeNode(int(value))
            node.left = buildTree(preorder)
            node.right = buildTree(preorder)
            return node

        preorder = data.split(",")[:-1]
        return buildTree(preorder)


# ================= 辅助工具函数 =================
def list_to_tree(lst):
    """将 LeetCode 格式的层序遍历列表转换为二叉树"""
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
    """将二叉树转换为 LeetCode 格式的层序遍历列表"""
    if not root:
        return []
    result, queue = [], [root]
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


# ================= 单元测试类 =================
class TestCodec(unittest.TestCase):
    def setUp(self):
        self.codec = Codec()

    def test_example_1(self):
        """测试示例 1: [1,2,3,null,null,4,5]"""
        original_list = [1, 2, 3, None, None, 4, 5]
        root = list_to_tree(original_list)

        # 序列化
        serialized_data = self.codec.serialize(root)
        # 反序列化
        deserialized_root = self.codec.deserialize(serialized_data)
        # 转回列表进行对比
        result_list = tree_to_list(deserialized_root)

        self.assertEqual(result_list, original_list)

    def test_example_2(self):
        """测试示例 2: 空树 []"""
        original_list = []
        root = list_to_tree(original_list)

        serialized_data = self.codec.serialize(root)
        deserialized_root = self.codec.deserialize(serialized_data)
        result_list = tree_to_list(deserialized_root)

        self.assertEqual(result_list, original_list)

    def test_single_node(self):
        """边界测试: 只有一个根节点"""
        original_list = [1]
        root = list_to_tree(original_list)

        serialized_data = self.codec.serialize(root)
        deserialized_root = self.codec.deserialize(serialized_data)
        result_list = tree_to_list(deserialized_root)

        self.assertEqual(result_list, original_list)

    def test_left_skewed_tree(self):
        """测试: 只有左子树的倾斜树"""
        original_list = [1, 2, None, 3]
        root = list_to_tree(original_list)

        serialized_data = self.codec.serialize(root)
        deserialized_root = self.codec.deserialize(serialized_data)
        result_list = tree_to_list(deserialized_root)

        self.assertEqual(result_list, original_list)

    def test_right_skewed_tree(self):
        """测试: 只有右子树的倾斜树"""
        original_list = [1, None, 2, None, 3]
        root = list_to_tree(original_list)

        serialized_data = self.codec.serialize(root)
        deserialized_root = self.codec.deserialize(serialized_data)
        result_list = tree_to_list(deserialized_root)

        self.assertEqual(result_list, original_list)

    def test_negative_values(self):
        """测试: 包含负数值"""
        original_list = [-1, -2, -3, None, None, -4, -5]
        root = list_to_tree(original_list)

        serialized_data = self.codec.serialize(root)
        deserialized_root = self.codec.deserialize(serialized_data)
        result_list = tree_to_list(deserialized_root)

        self.assertEqual(result_list, original_list)


if __name__ == "__main__":
    unittest.main()
