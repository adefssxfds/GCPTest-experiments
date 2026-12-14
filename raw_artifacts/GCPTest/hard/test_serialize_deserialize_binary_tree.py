import pytest
from serialize_deserialize_binary_tree import Codec, TreeNode


# Helper function to create a TreeNode from list representation
def create_tree_from_list(values):
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while i < len(values):
        current = queue.pop(0)
        if values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1
    return root


# Helper function to get level-order list with None placeholders
def get_level_order_with_none(root):
    if root is None:
        return []

    result = []
    queue = [root]

    while queue:
        current = queue.pop(0)
        if current:
            result.append(current.val)
            queue.append(current.left)
            queue.append(current.right)
        else:
            result.append(None)

    while result and result[-1] is None:
        result.pop()

    return result


# Helper function to compare two trees
def trees_equal(root1, root2):
    if not root1 and not root2:
        return True
    if not root1 or not root2:
        return False
    if root1.val != root2.val:
        return False
    return trees_equal(root1.left, root2.left) and trees_equal(root1.right, root2.right)


# Test cases for serialize
def test_serialize_correct_tree():
    root = create_tree_from_list([1, 2, 3, None, None, 4, 5])
    codec = Codec()
    serialized = codec.serialize(root)

    assert serialized is not None
    assert isinstance(serialized, str)

    restored = codec.deserialize(serialized)
    assert trees_equal(root, restored)


def test_serialize_empty_tree():
    root = create_tree_from_list([])
    codec = Codec()
    serialized = codec.serialize(root)

    restored = codec.deserialize(serialized)

    if serialized == "":
        assert restored is None
    else:
        assert codec.serialize(restored) == serialized


def test_serialize_single_node_tree():
    root = create_tree_from_list([1])
    codec = Codec()
    serialized = codec.serialize(root)

    restored = codec.deserialize(serialized)
    assert trees_equal(root, restored)


# Test cases for deserialize
def test_deserialize_correct_tree():
    codec = Codec()

    root = create_tree_from_list([1, 2, 3, None, None, 4, 5])
    correct_format = codec.serialize(root)

    deserialized = codec.deserialize(correct_format)

    assert trees_equal(root, deserialized)


def test_deserialize_empty_tree():
    codec = Codec()

    root = None
    correct_format = codec.serialize(root)

    deserialized = codec.deserialize(correct_format)

    assert deserialized is None


def test_deserialize_single_node_tree():
    codec = Codec()

    root = create_tree_from_list([1])
    correct_format = codec.serialize(root)

    deserialized = codec.deserialize(correct_format)

    assert trees_equal(root, deserialized)


# Test cases for TreeNode class
def test_TreeNode():
    """测试TreeNode类"""
    node = TreeNode(1)
    assert node.val == 1
    assert node.left is None
    assert node.right is None

    node.left = TreeNode(2)
    assert node.left.val == 2
    assert node.left.left is None
    assert node.left.right is None

    node.right = TreeNode(3)
    assert node.right.val == 3
    assert node.right.left is None
    assert node.right.right is None


# Test cases for Codec class - 修正为可逆性测试
def test_Codec():
    """测试Codec类的完整流程"""
    codec = Codec()

    root1 = create_tree_from_list([1, 2, 3, None, None, 4, 5])
    serialized1 = codec.serialize(root1)
    deserialized1 = codec.deserialize(serialized1)
    assert trees_equal(root1, deserialized1)

    root2 = create_tree_from_list([])
    serialized2 = codec.serialize(root2)
    deserialized2 = codec.deserialize(serialized2)

    if root2 is None and deserialized2 is None:
        assert True
    elif root2 is not None and deserialized2 is not None:
        assert trees_equal(root2, deserialized2)
    else:
        assert False, "空树处理不一致"

    root3 = create_tree_from_list([1])
    serialized3 = codec.serialize(root3)
    deserialized3 = codec.deserialize(serialized3)
    assert trees_equal(root3, deserialized3)


def test_serialize_deserialize_roundtrip():
    codec = Codec()

    test_cases = [
        [],
        [1],
        [1, 2],
        [1, None, 2],
        [1, 2, 3],
        [1, 2, 3, 4, 5, 6, 7],
        [1, 2, 3, None, None, 4, 5],
    ]

    for values in test_cases:
        root = create_tree_from_list(values)
        data = codec.serialize(root)
        restored = codec.deserialize(data)

        if root is None and restored is None:
            assert True
        elif root is not None and restored is not None:

            original_level = get_level_order_with_none(root)
            restored_level = get_level_order_with_none(restored)
            assert original_level == restored_level, f"树不匹配: 原始{original_level}, 恢复{restored_level}"
        else:
            assert False, f"树结构不一致: 原始{root}, 恢复{restored}"


def test_edge_cases():
    """测试边界情况"""
    codec = Codec()

    root1 = TreeNode(-1)
    root1.left = TreeNode(-2)
    root1.right = TreeNode(3)
    data1 = codec.serialize(root1)
    restored1 = codec.deserialize(data1)
    assert trees_equal(root1, restored1)

    root2 = TreeNode(1000)
    root2.left = TreeNode(-1000)
    data2 = codec.serialize(root2)
    restored2 = codec.deserialize(data2)
    assert trees_equal(root2, restored2)

    root3 = TreeNode(1)
    root3.left = TreeNode(2)
    root3.left.left = TreeNode(3)
    root3.left.left.left = TreeNode(4)
    data3 = codec.serialize(root3)
    restored3 = codec.deserialize(data3)
    assert trees_equal(root3, restored3)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])