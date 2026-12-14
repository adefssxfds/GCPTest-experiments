import unittest
from typing import Optional, List
import random

# ==================== 您的函数实现 ====================


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def delete_duplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    """迭代版本：删除排序链表中的重复元素"""
    if not head:
        return None

    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next

    return head


def delete_duplicates_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """递归版本：删除排序链表中的重复元素"""
    if not head or not head.next:
        return head
    head.next = delete_duplicates_recursive(head.next)
    if head.val == head.next.val:
        return head.next

    return head


def delete_duplicates_alternative(head: Optional[ListNode]) -> Optional[ListNode]:
    """使用哨兵节点的迭代版本"""
    if not head:
        return None

    sentinel = ListNode(0)
    sentinel.next = head
    curr = head

    while curr and curr.next:
        if curr.val == curr.next.val:
            curr.next = curr.next.next
        else:
            curr = curr.next

    return sentinel.next


def list_to_array(head: Optional[ListNode]) -> List[int]:
    """将链表转换为数组（用于测试）"""
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


def array_to_list(arr: List[int]) -> Optional[ListNode]:
    """将数组转换为链表（用于测试）"""
    if not arr:
        return None

    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next

    return head


# ==================== 辅助函数 ====================


def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """创建链表的便捷函数"""
    return array_to_list(values)


def linked_list_to_string(head: Optional[ListNode]) -> str:
    """将链表转换为字符串表示"""
    values = list_to_array(head)
    return " -> ".join(str(v) for v in values) if values else "Empty"


def compare_linked_lists(head1: Optional[ListNode], head2: Optional[ListNode]) -> bool:
    """比较两个链表是否相等"""
    curr1, curr2 = head1, head2
    while curr1 and curr2:
        if curr1.val != curr2.val:
            return False
        curr1 = curr1.next
        curr2 = curr2.next
    return curr1 is None and curr2 is None


# ==================== 单元测试类 ====================


class TestDeleteDuplicates(unittest.TestCase):
    """删除排序链表重复元素的完整测试套件"""

    def setUp(self):
        """每个测试前运行"""
        self.functions = [
            ("delete_duplicates", delete_duplicates),
            ("delete_duplicates_recursive", delete_duplicates_recursive),
            ("delete_duplicates_alternative", delete_duplicates_alternative),
        ]

    def assert_chain_equal(self, result, expected_values):
        """断言链表结果与期望数组相等"""
        result_values = list_to_array(result)
        self.assertEqual(
            result_values,
            expected_values,
            f"期望 {expected_values}, 实际 {result_values}",
        )

    # ---------- 示例测试 ----------

    def test_example_1(self):
        """测试示例1: [1,1,2] -> [1,2]"""
        expected = [1, 2]
        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list([1, 1, 2])
                result = func(head)
                self.assert_chain_equal(result, expected)

    def test_example_2(self):
        """测试示例2: [1,1,2,3,3] -> [1,2,3]"""
        expected = [1, 2, 3]
        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list([1, 1, 2, 3, 3])
                result = func(head)
                self.assert_chain_equal(result, expected)

    # ---------- 边界条件测试 ----------

    def test_empty_list(self):
        """测试空链表"""
        expected = []
        for name, func in self.functions:
            with self.subTest(method=name):
                result = func(None)
                self.assert_chain_equal(result, expected)

    def test_single_node(self):
        """测试只有一个节点的链表"""
        expected = [1]
        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list([1])
                result = func(head)
                self.assert_chain_equal(result, expected)

    def test_two_nodes_same(self):
        """测试两个相同值的节点"""
        expected = [1]
        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list([1, 1])
                result = func(head)
                self.assert_chain_equal(result, expected)

    def test_two_nodes_different(self):
        """测试两个不同值的节点"""
        expected = [1, 2]
        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list([1, 2])
                result = func(head)
                self.assert_chain_equal(result, expected)

    # ---------- 各种重复情况测试 ----------

    def test_all_same(self):
        """测试所有元素都相同"""
        test_cases = [
            ([1, 1, 1, 1], [1]),
            ([2, 2, 2, 2, 2], [2]),
            ([5, 5, 5], [5]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    def test_no_duplicates(self):
        """测试没有重复元素"""
        test_cases = [
            [1, 2, 3, 4, 5],
            [1, 2, 3],
            [1],
            [-3, -2, -1, 0, 1, 2, 3],
        ]
        for values in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, values)

    def test_duplicates_at_beginning(self):
        """测试重复元素在开头"""
        test_cases = [
            ([1, 1, 1, 2, 3], [1, 2, 3]),
            ([1, 1, 2, 3, 4], [1, 2, 3, 4]),
            ([1, 1, 1, 1, 2], [1, 2]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    def test_duplicates_at_end(self):
        """测试重复元素在末尾"""
        test_cases = [
            ([1, 2, 3, 3, 3], [1, 2, 3]),
            ([1, 2, 3, 4, 4], [1, 2, 3, 4]),
            ([1, 2, 2, 2, 2], [1, 2]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    def test_duplicates_in_middle(self):
        """测试重复元素在中间"""
        test_cases = [
            ([1, 2, 2, 3, 4], [1, 2, 3, 4]),
            ([1, 2, 2, 2, 3], [1, 2, 3]),
            ([1, 2, 2, 3, 3, 4], [1, 2, 3, 4]),
            ([1, 2, 3, 3, 4, 5], [1, 2, 3, 4, 5]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    def test_multiple_groups_of_duplicates(self):
        """测试多组重复元素"""
        test_cases = [
            ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
            ([1, 1, 2, 3, 3, 4, 4, 5], [1, 2, 3, 4, 5]),
            ([1, 1, 2, 2, 3, 3, 4, 4], [1, 2, 3, 4]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    # ---------- 负数测试 ----------

    def test_negative_numbers(self):
        """测试负数"""
        test_cases = [
            ([-3, -3, -2, -1, -1], [-3, -2, -1]),
            ([-5, -5, -4, -3, -3, -2], [-5, -4, -3, -2]),
            ([-10, -9, -8, -8, -7], [-10, -9, -8, -7]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    # ---------- 零和正数混合测试 ----------

    def test_mixed_with_zero(self):
        """测试包含0的混合数字"""
        test_cases = [
            ([0, 0, 1, 2], [0, 1, 2]),
            ([-1, 0, 0, 1], [-1, 0, 1]),
            ([-2, -1, 0, 0, 1, 1, 2], [-2, -1, 0, 1, 2]),
        ]
        for values, expected in test_cases:
            for name, func in self.functions:
                with self.subTest(method=name, values=values):
                    head = array_to_list(values)
                    result = func(head)
                    self.assert_chain_equal(result, expected)

    # ---------- 链表结构完整性测试 ----------

    def test_does_not_create_new_nodes(self):
        """测试不创建新节点（迭代版本应该复用原节点）"""
        values = [1, 1, 2, 2, 3]
        head = array_to_list(values)

        # 获取所有原始节点
        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next

        result = delete_duplicates(head)

        # 检查结果中的每个节点是否都是原始节点
        result_nodes = []
        curr = result
        while curr:
            result_nodes.append(curr)
            curr = curr.next

        # 所有结果节点应该是原始节点中的一部分
        for node in result_nodes:
            self.assertIn(node, nodes, "结果节点应该来自原始链表")

    # ---------- 一致性测试 ----------

    def test_consistency_all_methods(self):
        """测试所有方法产生相同结果"""
        test_cases = [
            [1, 1, 2],
            [1, 1, 2, 3, 3],
            [1, 1, 1],
            [1, 2, 3, 4, 5],
            [1, 1, 2, 2, 3, 3, 4, 4],
            [-1, -1, 0, 0, 1, 1],
            [1] * 10,
            list(range(1, 21)),
        ]

        for values in test_cases:
            # 每种方法独立测试
            head1 = array_to_list(values)
            result1 = delete_duplicates(head1)

            head2 = array_to_list(values)
            result2 = delete_duplicates_recursive(head2)

            head3 = array_to_list(values)
            result3 = delete_duplicates_alternative(head3)

            result1_values = list_to_array(result1)
            result2_values = list_to_array(result2)
            result3_values = list_to_array(result3)

            self.assertEqual(result1_values, result2_values, f"不一致: {values}")
            self.assertEqual(result2_values, result3_values, f"不一致: {values}")
            self.assertEqual(result1_values, result3_values, f"不一致: {values}")

    # ---------- 类型测试 ----------

    def test_return_type(self):
        """测试返回类型是否正确"""
        values = [1, 1, 2]
        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list(values)
                result = func(head)
                if values:  # 非空链表
                    self.assertIsInstance(result, ListNode)
                else:
                    self.assertIsNone(result)

    # ---------- 大列表测试 ----------

    def test_large_list(self):
        """测试大列表"""
        # 创建包含300个节点的链表（最大值）
        values = [i // 2 for i in range(300)]  # 每个值重复两次
        expected = list(range(150))

        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list(values)
                result = func(head)
                self.assert_chain_equal(result, expected)

    def test_large_all_same(self):
        """测试所有元素都相同的大列表"""
        values = [5] * 300
        expected = [5]

        for name, func in self.functions:
            with self.subTest(method=name):
                head = array_to_list(values)
                result = func(head)
                self.assert_chain_equal(result, expected)


# ==================== 辅助测试函数 ====================


def run_basic_tests():
    """运行基础测试"""
    print("\n" + "=" * 60)
    print("基础功能测试")
    print("=" * 60)

    test_cases = [
        ([1, 1, 2], [1, 2], "示例1"),
        ([1, 1, 2, 3, 3], [1, 2, 3], "示例2"),
        ([], [], "空链表"),
        ([1], [1], "单节点"),
        ([1, 1, 1], [1], "全相同"),
        ([1, 2, 3], [1, 2, 3], "无重复"),
        ([1, 1, 2, 2, 3, 3], [1, 2, 3], "多组重复"),
    ]

    functions = [
        ("delete_duplicates", delete_duplicates),
        ("delete_duplicates_recursive", delete_duplicates_recursive),
        ("delete_duplicates_alternative", delete_duplicates_alternative),
    ]

    for func_name, func in functions:
        print(f"\n测试函数: {func_name}")
        print("-" * 40)
        all_passed = True

        for values, expected, description in test_cases:
            head = array_to_list(values)
            result = func(head)
            result_values = list_to_array(result)

            if result_values == expected:
                print(f"  ✓ {description}: {values} -> {result_values}")
            else:
                print(f"  ✗ {description}: 期望 {expected}, 实际 {result_values}")
                all_passed = False

        print(f"  结果: {'全部通过 ✓' if all_passed else '存在失败 ✗'}")


def visualize_process():
    """可视化展示删除重复元素的过程"""
    print("\n" + "=" * 60)
    print("删除重复元素过程可视化")
    print("=" * 60)

    test_cases = [
        [1, 1, 2, 3, 3],
        [1, 1, 1, 2, 2, 3],
        [1, 2, 2, 3, 3, 3, 4],
    ]

    for values in test_cases:
        print(f"\n原始链表: {' -> '.join(map(str, values))}")
        print("-" * 40)

        # 使用迭代方法
        head = array_to_list(values)
        print("迭代方法:")
        print(f"  初始: {linked_list_to_string(head)}")

        curr = head
        step = 0
        while curr and curr.next:
            if curr.val == curr.next.val:
                print(f"  步骤{step + 1}: 发现重复 {curr.val}, 跳过节点")
                curr.next = curr.next.next
            else:
                print(f"  步骤{step + 1}: {curr.val} != {curr.next.val}, 移动指针")
                curr = curr.next
            step += 1
            print(f"         当前链表: {linked_list_to_string(head)}")

        print(f"  结果: {linked_list_to_string(head)}")

        # 使用递归方法
        print("\n递归方法:")
        head = array_to_list(values)
        result = delete_duplicates_recursive(head)
        print(f"  结果: {linked_list_to_string(result)}")
        print()


def compare_methods():
    """比较三种方法的执行结果"""
    print("\n" + "=" * 60)
    print("三种方法结果对比")
    print("=" * 60)

    test_cases = [
        [1, 1, 2],
        [1, 1, 2, 3, 3],
        [1, 1, 1, 1],
        [1, 2, 3, 4, 5],
        [1, 1, 2, 2, 3, 3, 4],
        [-1, -1, 0, 1, 1, 2],
    ]

    for values in test_cases:
        print(f"\n输入: {values}")
        print("-" * 40)

        head1 = array_to_list(values)
        result1 = delete_duplicates(head1)

        head2 = array_to_list(values)
        result2 = delete_duplicates_recursive(head2)

        head3 = array_to_list(values)
        result3 = delete_duplicates_alternative(head3)

        print(f"  迭代     : {linked_list_to_string(result1)}")
        print(f"  递归     : {linked_list_to_string(result2)}")
        print(f"  哨兵     : {linked_list_to_string(result3)}")

        r1 = list_to_array(result1)
        r2 = list_to_array(result2)
        r3 = list_to_array(result3)

        print(f"  三者一致: {'✓' if r1 == r2 == r3 else '✗'}")


def run_edge_case_tests():
    """运行边界条件测试"""
    print("\n" + "=" * 60)
    print("边界条件测试")
    print("=" * 60)

    edge_cases = [
        ("空链表", [], []),
        ("单个节点", [1], [1]),
        ("两个相同节点", [1, 1], [1]),
        ("两个不同节点", [1, 2], [1, 2]),
        ("三个相同节点", [1, 1, 1], [1]),
        ("开头重复", [1, 1, 1, 2, 3], [1, 2, 3]),
        ("末尾重复", [1, 2, 3, 3, 3], [1, 2, 3]),
        ("中间重复", [1, 2, 2, 2, 3], [1, 2, 3]),
        ("全部相同5个", [5, 5, 5, 5, 5], [5]),
        ("负数重复", [-1, -1, 0, 0, 1], [-1, 0, 1]),
    ]

    for name, values, expected in edge_cases:
        print(f"\n测试: {name}")
        print(f"  输入: {values}")
        print(f"  期望: {expected}")

        for func_name, func in [
            ("迭代", delete_duplicates),
            ("递归", delete_duplicates_recursive),
            ("哨兵", delete_duplicates_alternative),
        ]:
            head = array_to_list(values)
            result = func(head)
            result_values = list_to_array(result)
            status = "✓" if result_values == expected else "✗"
            print(f"    {func_name}: {result_values} {status}")


def performance_test():
    """性能测试"""
    print("\n" + "=" * 60)
    print("性能测试")
    print("=" * 60)

    import time

    sizes = [10, 50, 100, 200, 300]
    functions = [
        ("迭代", delete_duplicates),
        ("递归", delete_duplicates_recursive),
        ("哨兵", delete_duplicates_alternative),
    ]

    for size in sizes:
        # 创建包含重复元素的链表
        values = []
        for i in range(size // 2 + 1):
            values.extend([i] * 2)
        values = values[:size]

        print(f"\n链表大小: {size}")
        print("-" * 40)

        for name, func in functions:
            head = array_to_list(values)

            start = time.perf_counter()
            result = func(head)
            end = time.perf_counter()

            elapsed = (end - start) * 1000  # 毫秒
            result_values = list_to_array(result)

            print(f"  {name:8} : {elapsed:8.3f} ms, 结果长度: {len(result_values)}")


# ==================== 主程序 ====================

if __name__ == "__main__":
    print("=" * 60)
    print("删除排序链表重复元素 - 完整测试套件")
    print("=" * 60)

    # 1. 基础功能测试
    run_basic_tests()

    # 2. 边界条件测试
    run_edge_case_tests()

    # 3. 对比三种方法
    compare_methods()

    # 4. 可视化展示
    visualize_process()

    # 5. 性能测试
    performance_test()

    # 6. 运行单元测试
    print("\n" + "=" * 60)
    print("运行单元测试")
    print("=" * 60)
    unittest.main(argv=[""], exit=False, verbosity=2)

    # 7. 额外的随机测试
    print("\n" + "=" * 60)
    print("随机测试 (100个随机链表)")
    print("=" * 60)

    all_passed = True
    for i in range(100):
        # 生成随机排序链表
        length = random.randint(0, 30)
        if length == 0:
            values = []
        else:
            # 生成排序数组（可能有重复）
            values = []
            for _ in range(length):
                if values and random.random() < 0.3:  # 30%概率重复
                    values.append(values[-1])
                else:
                    values.append(random.randint(-10, 10))
            values.sort()

        # 计算期望结果
        expected = sorted(set(values))

        # 测试所有方法
        for func in [
            delete_duplicates,
            delete_duplicates_recursive,
            delete_duplicates_alternative,
        ]:
            head = array_to_list(values)
            result = func(head)
            result_values = list_to_array(result)

            if result_values != expected:
                print(f"  ✗ 失败: {values} -> {result_values}, 期望 {expected}")
                all_passed = False
                break

    if all_passed:
        print("  ✓ 所有随机测试通过")

    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)
