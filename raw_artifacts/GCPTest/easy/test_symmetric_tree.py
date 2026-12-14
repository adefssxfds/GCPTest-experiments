# Helper function to create a TreeNode
def create_tree(values):
    if not values:
        return None
    root = symmetric_tree.TreeNode(values[0])
    queue = [root]
    i = 1
    while i < len(values):
        node = queue.pop(0)
        if values[i] is not None:
            node.left = symmetric_tree.TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = symmetric_tree.TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

# Test cases for is_symmetric
import symmetric_tree

def test_is_symmetric_true():
    """Test is_symmetric with true symmetric tree"""
    root = create_tree([1, 2, 2, 3, 4, 4, 3])
    assert symmetric_tree.is_symmetric(root) == True

def test_is_symmetric_false():
    """Test is_symmetric with false symmetric tree"""
    root = create_tree([1, 2, 2, None, 3, None, 3])
    assert symmetric_tree.is_symmetric(root) == False

def test_is_symmetric_single_node():
    """Test is_symmetric with single node tree"""
    root = create_tree([1])
    assert symmetric_tree.is_symmetric(root) == True

# Test cases for is_symmetric_iterative
def test_is_symmetric_iterative_true():
    """Test is_symmetric_iterative with true symmetric tree"""
    root = create_tree([1, 2, 2, 3, 4, 4, 3])
    assert symmetric_tree.is_symmetric_iterative(root) == True

def test_is_symmetric_iterative_false():
    """Test is_symmetric_iterative with false symmetric tree"""
    root = create_tree([1, 2, 2, None, 3, None, 3])
    assert symmetric_tree.is_symmetric_iterative(root) == False

def test_is_symmetric_iterative_single_node():
    """Test is_symmetric_iterative with single node tree"""
    root = create_tree([1])
    assert symmetric_tree.is_symmetric_iterative(root) == True

# Test cases for is_mirror
def test_is_mirror_true():
    """Test is_mirror with true symmetric trees"""
    root1 = create_tree([1, 2, 2])
    root2 = create_tree([2, 1, 2])
    assert is_mirror(root1.left, root2.right) == True

def test_is_mirror_false():
    """Test is_mirror with false symmetric trees"""
    root1 = create_tree([1, 2, 3])
    root2 = create_tree([2, 3, 1])
    assert is_mirror(root1.left, root2.right) == False

def test_is_mirror_single_node():
    """Test is_mirror with single node tree"""
    root1 = create_tree([1])
    root2 = create_tree([1])
    assert is_mirror(root1.left, root2.right) == True

# Test cases for TreeNode class
def test_TreeNode():
    """Test TreeNode class"""
    node = symmetric_tree.TreeNode(1)
    assert node.val == 1
    assert node.left is None
    assert node.right is None

def test_TreeNode_with_left_and_right():
    """Test TreeNode class with left and right children"""
    left = symmetric_tree.TreeNode(2)
    right = symmetric_tree.TreeNode(3)
    node = symmetric_tree.TreeNode(1, left, right)
    assert node.val == 1
    assert node.left == left
    assert node.right == right

# ===== 补充测试（迭代优化） =====

def test_is_symmetric_empty_tree():
    # 测试空树
    root = None
    assert symmetric_tree.is_symmetric(root) == True


### 测试未覆盖行 28



def test_is_symmetric_iterative_empty_tree():
    # 测试空树
    root = None
    assert symmetric_tree.is_symmetric_iterative(root) == True


### 测试未覆盖行 41



def test_is_mirror_iterative_empty_tree():
    # 测试空树
    root = None
    assert is_mirror(root, root) == True

def test_create_tree():
    # 测试 create_tree 函数能否正确创建一个节点
    node = create_tree([1])
    assert node.val == 1
    assert node.left is None
    assert node.right is None


def test_create_tree_with_left_and_right():
    # 测试 create_tree 函数能否正确创建一个具有左右子节点的节点
    node = create_tree([1, 2])
    assert node.val == 1
    assert node.left.val == 2
    assert node.right is None


def test_create_tree_symmetric():
    # 测试 create_tree 函数能否正确创建一个对称的树
    tree = create_tree([1, 2, 2, 3, 4, 4, 3])
    assert symmetric_tree.is_symmetric(tree) == True


def test_create_tree_asymmetric():
    # 测试 create_tree 函数能否正确创建一个不对称的树
    tree = create_tree([1, 2, 3, 4, 5])
    assert symmetric_tree.is_symmetric(tree) == False


