import unittest
from typing import List
import random
import copy

# ==================== 您的函数实现 ====================


def remove_element(nums: List[int], val: int) -> int:
    """双指针方法：原地移除所有等于val的元素"""
    write_index = 0
    for read_index in range(len(nums)):
        if nums[read_index] != val:
            nums[write_index] = nums[read_index]
            write_index += 1
    return write_index


# ==================== 辅助函数 ====================


def validate_result(nums: List[int], k: int, val: int, original_length: int) -> bool:
    """验证结果是否正确"""
    # 检查数组长度是否改变
    if len(nums) != original_length:
        return False

    # 检查前k个元素是否都不等于val
    for i in range(k):
        if nums[i] == val:
            return False

    # 检查是否所有不等于val的元素都在前k个位置
    # 统计所有不等于val的元素数量
    total_not_val = 0
    for num in nums:
        if num != val:
            total_not_val += 1

    if total_not_val != k:
        return False

    return True


def print_array_state(nums: List[int], k: int, val: int, description: str = ""):
    """打印数组状态"""
    if description:
        print(f"  {description}")
    print(f"  k = {k}")

    # 显示前k个元素
    if k > 0:
        kept_part = nums[:k]
        print(f"  保留的元素 (前{k}个): {kept_part}")

    # 显示完整数组（用_表示忽略的部分）
    full_display = []
    for i, num in enumerate(nums):
        if i < k:
            full_display.append(str(num))
        else:
            full_display.append("_")
    print(f"  数组状态: [{', '.join(full_display)}]")


# ==================== 单元测试类 ====================


class TestRemoveElement(unittest.TestCase):
    """删除数组中指定元素的完整测试套件"""

    def setUp(self):
        """每个测试前运行"""
        self.function = remove_element

    def assert_remove_element(
        self, nums: List[int], val: int, expected_k: int, expected_kept: List[int]
    ):
        """断言删除元素的结果正确"""
        original_length = len(nums)
        test_nums = nums.copy()
        k = self.function(test_nums, val)

        # 检查返回值
        self.assertEqual(k, expected_k, f"返回的k={k}, 期望{expected_k}")

        # 检查前k个元素是否都不等于val
        for i in range(k):
            self.assertNotEqual(
                test_nums[i], val, f"位置{i}的值{test_nums[i]}等于val={val}"
            )

        # 检查前k个元素的集合是否与期望的保留元素集合相同（顺序可能不同）
        # 注意：由于顺序可能改变，我们检查集合相等，但保留所有元素
        actual_kept = sorted(test_nums[:k])
        expected_sorted = sorted(expected_kept)
        self.assertEqual(
            actual_kept,
            expected_sorted,
            f"保留的元素不匹配: 实际{actual_kept}, 期望{expected_sorted}",
        )

        # 检查数组长度不变
        self.assertEqual(len(test_nums), original_length, "数组长度被改变了")

        # 统计所有不等于val的元素数量
        total_not_val = sum(1 for num in test_nums if num != val)
        self.assertEqual(
            total_not_val, k, f"不等于{val}的元素总数{k}, 实际{total_not_val}"
        )

    # ---------- 示例测试 ----------

    def test_example_1(self):
        """测试示例1: nums=[3,2,2,3], val=3 -> k=2, nums=[2,2,_,_]"""
        nums = [3, 2, 2, 3]
        val = 3
        expected_k = 2
        expected_kept = [2, 2]
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    def test_example_2(self):
        """测试示例2: nums=[0,1,2,2,3,0,4,2], val=2 -> k=5"""
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        val = 2
        expected_k = 5
        expected_kept = [0, 1, 3, 0, 4]
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    # ---------- 边界条件测试 ----------

    def test_empty_array(self):
        """测试空数组"""
        nums = []
        val = 0
        expected_k = 0
        expected_kept = []
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    def test_all_elements_equal_to_val(self):
        """测试所有元素都等于val"""
        test_cases = [
            ([3, 3, 3], 3, []),
            ([1, 1, 1, 1], 1, []),
            ([0, 0, 0], 0, []),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_no_elements_equal_to_val(self):
        """测试没有元素等于val"""
        test_cases = [
            ([1, 2, 3], 4, [1, 2, 3]),
            ([0, 1, 2], 3, [0, 1, 2]),
            ([5, 6, 7], 10, [5, 6, 7]),
            ([1], 2, [1]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_single_element_equal_to_val(self):
        """测试单个元素等于val"""
        nums = [3]
        val = 3
        expected_k = 0
        expected_kept = []
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    def test_single_element_not_equal_to_val(self):
        """测试单个元素不等于val"""
        nums = [1]
        val = 2
        expected_k = 1
        expected_kept = [1]
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    # ---------- 各种删除情况测试 ----------

    def test_val_at_beginning(self):
        """测试val在开头"""
        test_cases = [
            ([3, 1, 2, 4], 3, [1, 2, 4]),
            ([2, 2, 3, 4], 2, [3, 4]),
            ([1, 2, 3, 4], 1, [2, 3, 4]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_val_at_end(self):
        """测试val在末尾"""
        test_cases = [
            ([1, 2, 4, 3], 3, [1, 2, 4]),
            ([1, 2, 3, 2], 2, [1, 3]),
            ([1, 2, 3, 4], 4, [1, 2, 3]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_val_in_middle(self):
        """测试val在中间"""
        test_cases = [
            ([1, 3, 2, 4], 3, [1, 2, 4]),
            ([1, 2, 2, 3], 2, [1, 3]),
            ([1, 2, 4, 5], 4, [1, 2, 5]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_multiple_occurrences(self):
        """测试val出现多次"""
        test_cases = [
            ([1, 2, 3, 2, 4, 2], 2, [1, 3, 4]),
            ([3, 3, 1, 2, 3, 4], 3, [1, 2, 4]),
            ([1, 1, 1, 2, 3], 1, [2, 3]),
            ([0, 1, 0, 2, 0, 3, 0], 0, [1, 2, 3]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    # ---------- 特定值测试 ----------

    def test_val_zero(self):
        """测试删除0"""
        test_cases = [
            ([0, 1, 0, 2, 0, 3], 0, [1, 2, 3]),
            ([0, 0, 0, 1, 2], 0, [1, 2]),
            ([1, 2, 3, 0, 0], 0, [1, 2, 3]),
            ([0], 0, []),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_val_max(self):
        """测试删除最大值100"""
        test_cases = [
            ([1, 2, 100, 3, 100], 100, [1, 2, 3]),
            ([100, 100, 100], 100, []),
            ([1, 2, 3], 100, [1, 2, 3]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    def test_val_min(self):
        """测试删除最小值0"""
        test_cases = [
            ([0, 1, 2, 3], 0, [1, 2, 3]),
            ([0, 0, 1, 2], 0, [1, 2]),
            ([1, 2, 3], 0, [1, 2, 3]),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)

    # ---------- 顺序测试 ----------

    def test_order_preservation(self):
        """测试相对顺序保持不变（应该保持）"""
        nums = [1, 2, 3, 2, 4, 2, 5]
        val = 2
        original_order = [x for x in nums if x != val]

        test_nums = nums.copy()
        k = self.function(test_nums, val)

        # 前k个元素应该保持相对顺序
        self.assertEqual(
            test_nums[:k],
            original_order,
            f"顺序被改变: 期望{original_order}, 实际{test_nums[:k]}",
        )

    def test_order_may_change(self):
        """注意：题目说顺序可以改变，但我们的实现保持顺序"""
        # 这个测试验证我们的实现确实保持顺序
        nums = [3, 2, 2, 3]
        val = 3
        test_nums = nums.copy()
        k = self.function(test_nums, val)
        self.assertEqual(test_nums[:k], [2, 2], "应该保持顺序")

    # ---------- 一致性测试 ----------

    def test_consistency_with_manual_method(self):
        """测试与手动方法的结果一致"""
        for _ in range(50):
            # 生成随机数组
            length = random.randint(0, 20)
            nums = [random.randint(0, 10) for _ in range(length)]
            val = random.randint(0, 10)

            # 手动计算结果
            expected_kept = [x for x in nums if x != val]
            expected_k = len(expected_kept)

            test_nums = nums.copy()
            k = self.function(test_nums, val)

            self.assertEqual(k, expected_k)
            self.assertEqual(sorted(test_nums[:k]), sorted(expected_kept))

    # ---------- 类型测试 ----------

    def test_return_type(self):
        """测试返回类型是否正确"""
        nums = [1, 2, 3]
        result = self.function(nums, 2)
        self.assertIsInstance(result, int)

    def test_modifies_array_in_place(self):
        """测试是否原地修改数组"""
        nums = [1, 2, 3, 2, 4]
        original_len = len(nums)
        k = self.function(nums, 2)

        self.assertEqual(len(nums), original_len, "数组长度应该不变")
        self.assertEqual(k, 3, "应该保留3个元素")
        for i in range(k):
            self.assertNotEqual(nums[i], 2, f"前{k}个元素包含val=2")

    # ---------- 大列表测试 ----------

    def test_large_array_all_same(self):
        """测试所有元素都相同的大数组"""
        nums = [5] * 100
        val = 5
        expected_k = 0
        expected_kept = []
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    def test_large_array_no_val(self):
        """测试没有val的大数组"""
        nums = [i % 10 for i in range(100)]
        val = 99
        expected_k = 100
        expected_kept = nums.copy()
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    def test_large_array_with_val(self):
        """测试包含val的大数组"""
        nums = [i % 5 for i in range(100)]
        val = 2
        expected_kept = [x for x in nums if x != val]
        expected_k = len(expected_kept)
        self.assert_remove_element(nums, val, expected_k, expected_kept)

    # ---------- 极端值测试 ----------

    def test_extreme_values(self):
        """测试极端值"""
        test_cases = [
            ([0, 50, 0, 50, 50], 50, [0, 0]),
            ([0, 1, 50, 2, 50], 50, [0, 1, 2]),
            ([50, 50, 50, 50], 50, []),
            ([0, 0, 0, 0], 0, []),
        ]
        for nums, val, expected_kept in test_cases:
            with self.subTest(nums=nums, val=val):
                self.assert_remove_element(nums, val, len(expected_kept), expected_kept)


# ==================== 辅助测试函数 ====================


def run_basic_tests():
    """运行基础测试"""
    print("\n" + "=" * 60)
    print("基础功能测试")
    print("=" * 60)

    test_cases = [
        ([3, 2, 2, 3], 3, 2, [2, 2], "示例1"),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2, 5, [0, 1, 3, 0, 4], "示例2"),
        ([], 0, 0, [], "空数组"),
        ([1], 1, 0, [], "单元素等于val"),
        ([1], 2, 1, [1], "单元素不等于val"),
        ([1, 1, 1], 1, 0, [], "全等于val"),
        ([1, 2, 3], 4, 3, [1, 2, 3], "无val"),
        ([1, 2, 2, 3], 2, 2, [1, 3], "多个val"),
    ]

    print("\n测试函数: remove_element")
    print("-" * 40)
    all_passed = True

    for nums, val, expected_k, expected_kept, description in test_cases:
        test_nums = nums.copy()
        k = remove_element(test_nums, val)

        # 检查前k个元素（排序后比较，因为顺序可能不同）
        actual_kept = sorted(test_nums[:k])
        expected_sorted = sorted(expected_kept)

        if k == expected_k and actual_kept == expected_sorted:
            print(f"  ✓ {description}: val={val}, k={k}, 保留={test_nums[:k]}")
        else:
            print(f"  ✗ {description}: val={val}")
            print(f"    期望 k={expected_k}, 保留={expected_kept}")
            print(f"    实际 k={k}, 保留={test_nums[:k]}")
            all_passed = False

    print(f"\n结果: {'全部通过 ✓' if all_passed else '存在失败 ✗'}")


def visualize_process():
    """可视化展示删除元素的过程"""
    print("\n" + "=" * 60)
    print("删除元素过程可视化")
    print("=" * 60)

    test_cases = [
        ([3, 2, 2, 3], 3),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2),
        ([1, 2, 3, 2, 4, 2, 5], 2),
        ([0, 1, 0, 2, 0, 3, 0], 0),
    ]

    for nums, val in test_cases:
        print(f"\n原始数组: {nums}, 要删除的值: {val}")
        print("-" * 40)

        test_nums = nums.copy()
        print("迭代过程:")

        write_index = 0
        for read_index in range(len(test_nums)):
            current = test_nums[read_index]
            if current != val:
                test_nums[write_index] = current
                write_index += 1
                print(f"  保留 {current}: {test_nums}")
            else:
                print(f"  跳过 {current}: {test_nums}")

        print(f"\n最终结果:")
        print_array_state(test_nums, write_index, val)


def compare_with_list_comprehension():
    """与列表推导式比较"""
    print("\n" + "=" * 60)
    print("与列表推导式结果对比")
    print("=" * 60)

    test_cases = [
        ([3, 2, 2, 3], 3),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2),
        ([1, 2, 3, 2, 4, 2, 5], 2),
        ([0, 1, 0, 2, 0, 3, 0], 0),
        ([1, 2, 3, 4, 5], 6),
        ([1, 1, 1, 1], 1),
    ]

    for nums, val in test_cases:
        print(f"\n输入: nums={nums}, val={val}")
        print("-" * 40)

        # 列表推导式结果（参考）
        expected_kept = [x for x in nums if x != val]

        # 我们的函数结果
        test_nums = nums.copy()
        k = remove_element(test_nums, val)

        print(f"  期望保留: {expected_kept}")
        print(f"  实际保留: {test_nums[:k]}")
        print(
            f"  一致: {'✓' if sorted(test_nums[:k]) == sorted(expected_kept) else '✗'}"
        )
        print(f"  k值: {k}")


def performance_test():
    """性能测试"""
    print("\n" + "=" * 60)
    print("性能测试")
    print("=" * 60)

    import time

    sizes = [1000, 5000, 10000, 50000, 100000]
    val = 5

    for size in sizes:
        # 生成随机数组
        nums = [random.randint(0, 10) for _ in range(size)]

        print(f"\n数组大小: {size}")
        print("-" * 40)

        test_nums = nums.copy()
        start = time.perf_counter()
        k = remove_element(test_nums, val)
        end = time.perf_counter()

        elapsed = (end - start) * 1000  # 毫秒

        # 验证结果
        not_val_count = sum(1 for x in test_nums[:k] if x != val)

        print(f"  执行时间: {elapsed:.3f} ms")
        print(f"  返回 k: {k}")
        print(f"  前{k}个元素都不等于{val}: {not_val_count == k}")


def edge_case_analysis():
    """边界条件详细分析"""
    print("\n" + "=" * 60)
    print("边界条件详细分析")
    print("=" * 60)

    edge_cases = [
        ("空数组", [], 5, 0, []),
        ("数组长度为1, val存在", [3], 3, 0, []),
        ("数组长度为1, val不存在", [1], 3, 1, [1]),
        ("所有元素都是val", [2, 2, 2, 2], 2, 0, []),
        ("没有元素是val", [1, 3, 5, 7], 2, 4, [1, 3, 5, 7]),
        ("val在开头", [3, 1, 2], 3, 2, [1, 2]),
        ("val在结尾", [1, 2, 3], 3, 2, [1, 2]),
        ("val在中间", [1, 3, 2], 3, 2, [1, 2]),
        ("val出现多次", [1, 3, 2, 3, 4], 3, 3, [1, 2, 4]),
        ("val=0", [0, 1, 0, 2], 0, 2, [1, 2]),
        ("val=50 (最大值)", [50, 1, 50, 2], 50, 2, [1, 2]),
        ("所有元素都不同且不等于val", [1, 2, 3, 4, 5], 6, 5, [1, 2, 3, 4, 5]),
    ]

    for name, nums, val, expected_k, expected_kept in edge_cases:
        print(f"\n测试: {name}")
        print(f"  输入: nums={nums}, val={val}")
        print(f"  期望: k={expected_k}, 保留={expected_kept}")

        test_nums = nums.copy()
        k = remove_element(test_nums, val)
        actual_kept = test_nums[:k]

        status = (
            "✓"
            if (k == expected_k and sorted(actual_kept) == sorted(expected_kept))
            else "✗"
        )
        print(f"  实际: k={k}, 保留={actual_kept} {status}")


def random_test_suite(num_tests: int = 100):
    """随机测试套件"""
    print("\n" + "=" * 60)
    print(f"随机测试 ({num_tests} 个随机数组)")
    print("=" * 60)

    all_passed = True
    failed_cases = []

    for i in range(num_tests):
        # 生成随机数组（长度0-20）
        length = random.randint(0, 20)
        nums = [random.randint(0, 50) for _ in range(length)]
        val = random.randint(0, 50)

        # 计算期望结果
        expected_kept = [x for x in nums if x != val]
        expected_k = len(expected_kept)

        # 执行函数
        test_nums = nums.copy()
        k = remove_element(test_nums, val)

        # 验证
        actual_kept = test_nums[:k]
        passed = k == expected_k and sorted(actual_kept) == sorted(expected_kept)

        if not passed:
            all_passed = False
            failed_cases.append((nums, val, expected_k, expected_kept, k, actual_kept))

        # 每20个打印进度
        if (i + 1) % 20 == 0:
            print(f"  已测试 {i + 1}/{num_tests} 个随机数组...")

    if all_passed:
        print("  ✓ 所有随机测试通过")
    else:
        print(f"  ✗ 有 {len(failed_cases)} 个测试失败")
        for i, (nums, val, expected_k, expected_kept, k, actual_kept) in enumerate(
            failed_cases[:5]
        ):
            print(f"\n  失败案例 {i + 1}:")
            print(f"    nums={nums}, val={val}")
            print(f"    期望: k={expected_k}, 保留={expected_kept}")
            print(f"    实际: k={k}, 保留={actual_kept}")

    return all_passed


# ==================== 主程序 ====================

if __name__ == "__main__":
    print("=" * 60)
    print("删除数组中指定元素 - 完整测试套件")
    print("=" * 60)

    # 1. 基础功能测试
    run_basic_tests()

    # 2. 边界条件分析
    edge_case_analysis()

    # 3. 与列表推导式比较
    compare_with_list_comprehension()

    # 4. 可视化展示
    visualize_process()

    # 5. 性能测试
    performance_test()

    # 6. 运行单元测试
    print("\n" + "=" * 60)
    print("运行单元测试")
    print("=" * 60)
    unittest.main(argv=[""], exit=False, verbosity=2)

    # 7. 随机测试
    random_test_suite(200)

    # 8. 额外的特殊情况测试
    print("\n" + "=" * 60)
    print("特殊情况测试")
    print("=" * 60)

    special_cases = [
        ([3, 2, 2, 3], 3, "示例1"),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2, "示例2"),
        ([], 0, "空数组"),
        ([5], 5, "单元素删除"),
        ([5], 10, "单元素不删除"),
        ([1, 2, 3, 4, 5], 3, "删除中间元素"),
        ([1, 2, 3, 4, 5], 1, "删除第一个元素"),
        ([1, 2, 3, 4, 5], 5, "删除最后一个元素"),
        ([1, 1, 1, 1, 1], 1, "全部删除"),
        ([0, 0, 1, 2, 0, 3], 0, "删除0"),
    ]

    for nums, val, description in special_cases:
        test_nums = nums.copy()
        k = remove_element(test_nums, val)
        print(f"\n{description}:")
        print(f"  输入: nums={nums}, val={val}")
        print(f"  输出: k={k}, nums={test_nums}")
        print(f"  前{k}个元素: {test_nums[:k]}")

    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)
