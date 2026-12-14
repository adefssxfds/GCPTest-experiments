from typing import List, Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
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