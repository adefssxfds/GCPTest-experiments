import unittest
from typing import Optional, List


# ==================== 链表节点定义 ====================
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None
    
    def __repr__(self):
        return f"ListNode({self.val})"


# ==================== 解法一：快慢指针（Floyd 判圈算法） ====================
def has_cycle(head: Optional[ListNode]) -> bool:
    """
    使用快慢指针判断链表是否有环。
    时间复杂度: O(n)
    空间复杂度: O(1)
    
    核心思想：
    - 慢指针每次走一步，快指针每次走两步
    - 如果有环，快指针最终会追上慢指针（相遇）
    - 如果无环，快指针会先到达终点（None）
    """
    if not head or not head.next:
        return False
    
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False


# ==================== 解法二：哈希集合 ====================
def has_cycle_hash_set(head: Optional[ListNode]) -> bool:
    """
    使用哈希集合记录访问过的节点。
    时间复杂度: O(n)
    空间复杂度: O(n)
    
    核心思想：
    - 遍历链表，将每个节点加入集合
    - 如果遇到已存在的节点，说明有环
    """
    if not head:
        return False
    
    visited = set()
    current = head
    
    while current:
        if current in visited:
            return True
        visited.add(current)
        current = current.next
    
    return False


# ==================== 辅助函数：创建测试链表 ====================
def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """根据值列表创建链表，返回头节点"""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def create_cycle_linked_list(values: List[int], pos: int) -> Optional[ListNode]:
    """
    创建带环的链表。
    
    Args:
        values: 节点值列表
        pos: 环的入口位置（0-indexed），-1 表示无环
    
    Returns:
        链表头节点
    """
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    nodes = [head]  # 保存所有节点引用，用于创建环
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
        nodes.append(current)
    
    # 创建环
    if pos != -1 and 0 <= pos < len(nodes):
        current.next = nodes[pos]
    
    return head


def get_cycle_entry_pos(head: Optional[ListNode]) -> int:
    """
    获取环的入口位置（用于验证），-1 表示无环。
    注意：此函数会修改链表结构，仅用于测试验证。
    """
    if not head:
        return -1
    
    visited = {}
    current = head
    index = 0
    
    while current:
        if current in visited:
            return visited[current]
        visited[current] = index
        current = current.next
        index += 1
    
    return -1


# ==================== 测试代码 ====================
class TestHasCycle(unittest.TestCase):
    """环形链表（Linked List Cycle）单元测试"""
    
    def _run_test_for_method(self, method, values: List[int], pos: int, expected: bool):
        """辅助方法：运行单个测试用例"""
        head = create_cycle_linked_list(values, pos)
        result = method(head)
        self.assertEqual(result, expected, 
                        f"values={values}, pos={pos} 时，期望 {expected}，实际 {result}")
    
    def _test_method_with_cases(self, method):
        """对指定方法运行所有测试用例"""
        test_cases = [
            # (values, pos, expected, description)
            ([3, 2, 0, -4], 1, True, "题目示例1：环连接到第1个节点"),
            ([1, 2], 0, True, "题目示例2：环连接到第0个节点"),
            ([1], -1, False, "题目示例3：单节点无环"),
            ([], -1, False, "空链表"),
            ([1, 2, 3, 4, 5], -1, False, "多节点无环"),
            ([1, 2, 3, 4, 5], 0, True, "环连接到头节点（整个链表成环）"),
            ([1, 2, 3, 4, 5], 4, True, "环连接到尾节点（尾连到自己）"),
            ([1, 2, 3, 4, 5], 2, True, "环连接到中间节点"),
            ([1, 1, 1, 1], 0, True, "相同值的节点，有环"),
            ([1, 1, 1, 1], -1, False, "相同值的节点，无环"),
            ([1, 2], 1, True, "两节点，尾连到自己"),
            ([1, 2, 3], 1, True, "三节点，环在中间"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, True, "长链表有环"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], -1, False, "长链表无环"),
        ]
        
        for values, pos, expected, description in test_cases:
            with self.subTest(method=method.__name__, values=values, pos=pos, description=description):
                self._run_test_for_method(method, values, pos, expected)
    
    def test_fast_slow_pointer(self):
        """测试快慢指针解法"""
        self._test_method_with_cases(has_cycle)
    
    def test_hash_set(self):
        """测试哈希集合解法"""
        self._test_method_with_cases(has_cycle_hash_set)
    
    def test_example_1(self):
        """测试题目示例1"""
        head = create_cycle_linked_list([3, 2, 0, -4], 1)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))
    
    def test_example_2(self):
        """测试题目示例2"""
        head = create_cycle_linked_list([1, 2], 0)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))
    
    def test_example_3(self):
        """测试题目示例3"""
        head = create_cycle_linked_list([1], -1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))
    
    def test_empty_list(self):
        """测试空链表"""
        self.assertFalse(has_cycle(None))
        self.assertFalse(has_cycle_hash_set(None))
    
    def test_single_node_no_cycle(self):
        """测试单节点无环"""
        head = ListNode(1)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))
    
    def test_single_node_cycle(self):
        """测试单节点自环"""
        head = ListNode(1)
        head.next = head
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))
    
    def test_two_nodes_cycle_to_first(self):
        """测试两节点环连接到第一个"""
        head = ListNode(1)
        head.next = ListNode(2)
        head.next.next = head
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))
    
    def test_two_nodes_no_cycle(self):
        """测试两节点无环"""
        head = ListNode(1)
        head.next = ListNode(2)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有测试用例输出一致"""
        test_cases = [
            ([3, 2, 0, -4], 1),
            ([1, 2], 0),
            ([1], -1),
            ([], -1),
            ([1, 2, 3, 4, 5], -1),
            ([1, 2, 3, 4, 5], 2),
            ([1, 1, 1, 1], 0),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),
        ]
        
        for values, pos in test_cases:
            with self.subTest(values=values, pos=pos):
                head1 = create_cycle_linked_list(values, pos)
                head2 = create_cycle_linked_list(values, pos)
                result1 = has_cycle(head1)
                result2 = has_cycle_hash_set(head2)
                self.assertEqual(result1, result2,
                               f"values={values}, pos={pos} 时两种方法结果不一致")
    
    def test_cycle_detection_accuracy(self):
        """验证环检测的准确性：确认检测到的环确实存在"""
        # 创建一个有环的链表
        head = create_cycle_linked_list([1, 2, 3, 4, 5], 2)  # 环入口在值为3的节点
        
        # 快慢指针应该返回True
        self.assertTrue(has_cycle(head))
        
        # 验证环确实存在且入口正确
        pos = get_cycle_entry_pos(head)
        self.assertEqual(pos, 2)
    
    def test_no_cycle_accuracy(self):
        """验证无环检测的准确性"""
        head = create_linked_list([1, 2, 3, 4, 5])
        
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))
        
        # 确认遍历能正常结束
        count = 0
        current = head
        while current:
            count += 1
            current = current.next
        self.assertEqual(count, 5)
    
    def test_tail_points_to_self(self):
        """测试尾节点指向自己（自环）"""
        head = ListNode(1)
        head.next = ListNode(2)
        head.next.next = head.next  # 尾节点指向自己
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))
    
    def test_large_list_with_cycle(self):
        """测试大规模链表有环"""
        values = list(range(1000))
        head = create_cycle_linked_list(values, 500)
        self.assertTrue(has_cycle(head))
        self.assertTrue(has_cycle_hash_set(head))
    
    def test_large_list_no_cycle(self):
        """测试大规模链表无环"""
        values = list(range(1000))
        head = create_linked_list(values)
        self.assertFalse(has_cycle(head))
        self.assertFalse(has_cycle_hash_set(head))
    
    def test_space_complexity_fast_slow(self):
        """验证快慢指针的空间复杂度为 O(1)"""
        # 快慢指针只使用了两个指针变量，不依赖额外数据结构
        # 这里通过代码审查确认（无法在运行时直接测量）
        import inspect
        source = inspect.getsource(has_cycle)
        self.assertNotIn('set(', source)
        self.assertNotIn('dict(', source)
        self.assertNotIn('list(', source)
    
    def test_space_complexity_hash_set(self):
        """验证哈希集合解法使用了额外空间"""
        import inspect
        source = inspect.getsource(has_cycle_hash_set)
        self.assertIn('set()', source)
    
    def test_fast_slow_meeting_point(self):
        """验证快慢指针在环内确实会相遇"""
        # 创建一个简单的环：1 -> 2 -> 3 -> 2...
        head = ListNode(1)
        node2 = ListNode(2)
        node3 = ListNode(3)
        head.next = node2
        node2.next = node3
        node3.next = node2  # 形成环 2->3->2
        
        # 手动模拟快慢指针
        slow = head
        fast = head
        steps = 0
        max_steps = 100  # 防止无限循环
        
        met = False
        while fast and fast.next and steps < max_steps:
            slow = slow.next
            fast = fast.next.next
            steps += 1
            if slow == fast:
                met = True
                break
        
        self.assertTrue(met, "快慢指针应在环内相遇")
        self.assertLess(steps, max_steps, "相遇步数不应过多")
    
    def test_no_modification_to_list(self):
        """验证算法不会修改原链表结构"""
        head = create_linked_list([1, 2, 3, 4, 5])
        
        # 保存原始结构
        original_values = []
        current = head
        while current:
            original_values.append(current.val)
            current = current.next
        
        # 运行算法
        has_cycle(head)
        has_cycle_hash_set(head)
        
        # 验证链表结构未被修改
        current = head
        i = 0
        while current:
            self.assertEqual(current.val, original_values[i])
            current = current.next
            i += 1
        self.assertEqual(i, len(original_values))


# ==================== 辅助函数：用于手动验证和演示 ====================
def demo_has_cycle(values: List[int], pos: int):
    """演示环检测过程"""
    head = create_cycle_linked_list(values, pos)
    has_cycle_result = has_cycle(head)
    has_cycle_hash_result = has_cycle_hash_set(head)
    
    cycle_pos = get_cycle_entry_pos(head)
    
    print(f"\n演示: values={values}, pos={pos}")
    print("-" * 50)
    print(f"快慢指针结果: {has_cycle_result}")
    print(f"哈希集合结果: {has_cycle_hash_result}")
    print(f"实际环入口位置: {cycle_pos}")
    print("-" * 50)


if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)
    
    # 可选：演示检测过程
    # demo_has_cycle([3, 2, 0, -4], 1)
    # demo_has_cycle([1, 2, 3, 4, 5], -1)