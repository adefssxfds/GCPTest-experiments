# ==========================
# TreeNode定义
# ==========================

class TreeNode(object):

    def __init__(self, x=0):
        self.val = x
        self.left = None
        self.right = None



# ==========================
# Codec
# ==========================

class Codec:


    def serialize(self, root):

        result = []


        def preorder(node):

            if node:

                result.append(str(node.val))

                preorder(node.left)

                preorder(node.right)

            else:

                result.append("#")


        preorder(root)


        return ",".join(result)



    def deserialize(self, data):


        values = iter(data.split(","))


        def build_tree():

            value = next(values)


            if value == "#":

                return None



            node = TreeNode(
                int(value)
            )


            node.left = build_tree()

            node.right = build_tree()


            return node



        return build_tree()



# ==========================
# 测试辅助函数
# ==========================

def build_tree(values):

    """
    根据LeetCode层序数组创建二叉树

    例如:
    [1,2,3,None,None,4,5]

          1
         / \
        2   3
           / \
          4   5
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




def tree_equal(root1, root2):

    """
    判断两棵树是否完全相同
    """

    if not root1 and not root2:

        return True


    if not root1 or not root2:

        return False


    return (

        root1.val == root2.val

        and tree_equal(root1.left, root2.left)

        and tree_equal(root1.right, root2.right)

    )



def level_order(root):

    """
    输出层序遍历方便查看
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

def test_codec():


    codec = Codec()



    test_cases = [


        # Example 1
        [
            1,
            2,
            3,
            None,
            None,
            4,
            5
        ],


        # Example 2 空树
        [],


        # 单节点
        [
            1
        ],


        # 完全二叉树
        [
            1,
            2,
            3,
            4,
            5,
            6,
            7
        ],


        # 左偏树
        [
            1,
            2,
            None,
            3
        ],


        # 右偏树
        [
            1,
            None,
            2,
            None,
            3
        ],


        # 负数节点
        [
            -1,
            -2,
            -3,
            None,
            4
        ]

    ]



    for values in test_cases:


        root = build_tree(values)


        print("\nOriginal:")

        print(level_order(root))



        # 序列化

        data = codec.serialize(root)


        print("Serialized:")

        print(data)



        # 反序列化

        new_root = codec.deserialize(data)



        print("Deserialized:")

        print(level_order(new_root))



        # 判断恢复结果

        assert tree_equal(
            root,
            new_root
        ), (

            f"Tree recover failed!\n"
            f"Input:{values}"
        )



    print("\nAll test cases passed!")




# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_codec()