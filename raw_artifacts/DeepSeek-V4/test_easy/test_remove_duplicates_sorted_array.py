import unittest
from typing import List
import random
import copy

# ==================== 您的函数实现 ====================


def remove_duplicates(nums: List[int]) -> int:
    """双指针方法：快慢指针"""
    if not nums:
        return 0
    write_index = 1
    for read_index in range(1, len(nums)):
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1

    return write_index


def remove_duplicates_alternative(nums: List[int]) -> int:
    """双指针方法：使用last_unique变量"""
    if not nums:
        return 0

    unique_count = 1
    last_unique = nums[0]

    for i in range(1, len(nums)):
        if nums[i] != last_unique:
            nums[unique_count] = nums[i]
            last_unique = nums[i]
            unique_count += 1

    return unique_count


def remove_duplicates_set_approach(nums: List[int]) -> int:
    """使用集合记录已见元素"""
    if not nums:
        return 0

    seen = set()
    write_index = 0

    for read_index in range(len(nums)):
        if nums[read_index] not in seen:
            seen.add(nums[read_index])
            nums[write_index] = nums[read_index]
            write_index += 1

    return write_index


def remove_duplicates_optimized(nums: List[int]) -> int:
    """优化版本：j指向最后一个唯一元素的位置"""
    if len(nums) <= 1:
        return len(nums)

    j = 0  # Position for next unique element

    for i in range(1, len(nums)):
        if nums[i] != nums[j]:
            j += 1
            nums[j] = nums[i]

    return j + 1


# ==================== 辅助函数 ====================


def validate_result(
    nums: List[int], expected_k: int, expected_unique: List[int]
) -> bool:
    """验证结果是否正确"""
    # 检查返回的k是否正确
    if expected_k != len(expected_unique):
        return False

    # 检查前k个元素是否包含所有唯一元素
    actual_unique = nums[:expected_k]
    if actual_unique != expected_unique:
        return False

    # 检查是否所有非唯一元素都被移到了后面（不需要检查具体值）
    # 但可以检查前k个元素都是唯一的
    seen = set()
    for i in range(expected_k):
        if nums[i] in seen:
            return False
        seen.add(nums[i])

    return True


def print_array_state(nums: List[int], k: int, description: str = ""):
    """打印数组状态"""
    if description:
        print(f"  {description}")
    print(f"  k = {k}")

    # 显示前k个元素
    if k > 0:
        unique_part = nums[:k]
        print(f"  前{k}个元素: {unique_part}")

    # 显示完整数组（用_表示忽略的部分）
    full_display = []
    for i, val in enumerate(nums):
        if i < k:
            full_display.append(str(val))
        else:
            full_display.append("_")
    print(f"  数组状态: [{', '.join(full_display)}]")


# ==================== 单元测试类 ====================


class TestRemoveDuplicates(unittest.TestCase):
    """删除排序数组重复元素的完整测试套件"""

    def setUp(self):
        """每个测试前运行"""
        self.functions = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized),
        ]

    def assert_remove_duplicates(
        self, nums: List[int], expected_k: int, expected_unique: List[int]
    ):
        """断言删除重复元素的结果正确"""
        for name, func in self.functions:
            with self.subTest(method=name):
                # 复制数组以避免修改原始测试数据
                test_nums = nums.copy()
                k = func(test_nums)

                # 检查返回值
                self.assertEqual(
                    k, expected_k, f"{name}: 返回的k={k}, 期望{expected_k}"
                )

                # 检查前k个元素
                actual_unique = test_nums[:k]
                self.assertEqual(
                    actual_unique,
                    expected_unique,
                    f"{name}: 前{k}个元素={actual_unique}, 期望{expected_unique}",
                )

                # 验证前k个元素都是唯一的
                seen = set()
                for val in actual_unique:
                    self.assertNotIn(val, seen, f"{name}: 前{k}个元素中有重复值{val}")
                    seen.add(val)

                # 验证数组长度没有改变
                self.assertEqual(len(test_nums), len(nums), f"{name}: 数组长度被改变了")

    # ---------- 示例测试 ----------

    def test_example_1(self):
        """测试示例1: [1,1,2] -> k=2, nums=[1,2,_]"""
        nums = [1, 1, 2]
        expected_k = 2
        expected_unique = [1, 2]
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    def test_example_2(self):
        """测试示例2: [0,0,1,1,1,2,2,3,3,4] -> k=5, nums=[0,1,2,3,4,_,_,_,_,_]"""
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        expected_k = 5
        expected_unique = [0, 1, 2, 3, 4]
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    # ---------- 边界条件测试 ----------

    def test_empty_array(self):
        """测试空数组"""
        nums = []
        expected_k = 0
        expected_unique = []
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    def test_single_element(self):
        """测试只有一个元素"""
        nums = [1]
        expected_k = 1
        expected_unique = [1]
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    def test_two_elements_same(self):
        """测试两个相同元素"""
        nums = [1, 1]
        expected_k = 1
        expected_unique = [1]
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    def test_two_elements_different(self):
        """测试两个不同元素"""
        nums = [1, 2]
        expected_k = 2
        expected_unique = [1, 2]
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    # ---------- 各种重复情况测试 ----------

    def test_all_elements_same(self):
        """测试所有元素都相同"""
        test_cases = [
            ([1, 1, 1, 1], [1]),
            ([2, 2, 2, 2, 2, 2], [2]),
            ([-5, -5, -5], [-5]),
            ([0, 0, 0, 0, 0], [0]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    def test_no_duplicates(self):
        """测试没有重复元素"""
        test_cases = [
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
            ([1, 2, 3], [1, 2, 3]),
            ([-3, -2, -1, 0, 1], [-3, -2, -1, 0, 1]),
            ([-10], [-10]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    def test_duplicates_at_beginning(self):
        """测试重复元素在开头"""
        test_cases = [
            ([1, 1, 1, 2, 3], [1, 2, 3]),
            ([1, 1, 2, 3, 4], [1, 2, 3, 4]),
            ([1, 1, 1, 1, 2], [1, 2]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    def test_duplicates_at_end(self):
        """测试重复元素在末尾"""
        test_cases = [
            ([1, 2, 3, 3, 3], [1, 2, 3]),
            ([1, 2, 3, 4, 4, 4], [1, 2, 3, 4]),
            ([1, 2, 2, 2, 2], [1, 2]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    def test_duplicates_in_middle(self):
        """测试重复元素在中间"""
        test_cases = [
            ([1, 2, 2, 3, 4], [1, 2, 3, 4]),
            ([1, 2, 2, 2, 3], [1, 2, 3]),
            ([1, 2, 2, 3, 3, 4], [1, 2, 3, 4]),
            ([1, 2, 3, 3, 4, 5], [1, 2, 3, 4, 5]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    def test_multiple_groups_of_duplicates(self):
        """测试多组重复元素"""
        test_cases = [
            ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
            ([1, 1, 2, 3, 3, 4, 4, 5], [1, 2, 3, 4, 5]),
            ([1, 1, 2, 2, 3, 3, 4, 4], [1, 2, 3, 4]),
            ([1, 1, 1, 2, 2, 3, 3, 4], [1, 2, 3, 4]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    # ---------- 负数测试 ----------

    def test_negative_numbers(self):
        """测试负数"""
        test_cases = [
            ([-3, -3, -2, -1, -1], [-3, -2, -1]),
            ([-5, -5, -4, -3, -3, -2], [-5, -4, -3, -2]),
            ([-10, -9, -8, -8, -7], [-10, -9, -8, -7]),
            ([-2, -2, -2, -1, 0, 0, 1], [-2, -1, 0, 1]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

    # ---------- 零和正数混合测试 ----------

    def test_mixed_with_zero(self):
        """测试包含0的混合数字"""
        test_cases = [
            ([0, 0, 1, 2], [0, 1, 2]),
            ([-1, 0, 0, 1], [-1, 0, 1]),
            ([-2, -1, 0, 0, 1, 1, 2], [-2, -1, 0, 1, 2]),
            ([-1, -1, 0, 0, 1, 1], [-1, 0, 1]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )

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

        for nums in test_cases:
            results = []
            for name, func in self.functions:
                test_nums = nums.copy()
                k = func(test_nums)
                unique_part = test_nums[:k]
                results.append((name, k, unique_part))

            # 检查所有方法的k和唯一元素都相同
            first_k, first_unique = results[0][1], results[0][2]
            for name, k, unique_part in results[1:]:
                self.assertEqual(k, first_k, f"k不同: {name}返回{k}, 期望{first_k}")
                self.assertEqual(
                    unique_part,
                    first_unique,
                    f"唯一元素不同: {name}返回{unique_part}, 期望{first_unique}",
                )

    # ---------- 类型测试 ----------

    def test_return_type(self):
        """测试返回类型是否正确"""
        for name, func in self.functions:
            with self.subTest(method=name):
                nums = [1, 1, 2]
                result = func(nums)
                self.assertIsInstance(result, int)

    def test_modifies_array_in_place(self):
        """测试是否原地修改数组"""
        for name, func in self.functions:
            with self.subTest(method=name):
                nums = [1, 1, 2, 2, 3]
                original_len = len(nums)
                k = func(nums)

                # 数组长度应该不变
                self.assertEqual(len(nums), original_len)

                # 前k个元素应该是唯一的
                self.assertEqual(len(set(nums[:k])), k)

    # ---------- 大列表测试 ----------

    def test_large_array_all_same(self):
        """测试所有元素都相同的大数组"""
        nums = [5] * 30000
        expected_k = 1
        expected_unique = [5]
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    def test_large_array_no_duplicates(self):
        """测试没有重复的大数组"""
        nums = list(range(30000))
        expected_k = 30000
        expected_unique = list(range(30000))
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    def test_large_array_with_duplicates(self):
        """测试有重复的大数组"""
        nums = [i // 2 for i in range(30000)]  # 每个值重复两次
        expected_k = 15000
        expected_unique = list(range(15000))
        self.assert_remove_duplicates(nums, expected_k, expected_unique)

    # ---------- 极端值测试 ----------

    def test_extreme_values(self):
        """测试极端值（-100和100）"""
        test_cases = [
            ([-100, -100, 100, 100], [-100, 100]),
            ([-100, -50, 0, 50, 100], [-100, -50, 0, 50, 100]),
            ([-100, -100, -100, 100, 100, 100], [-100, 100]),
        ]
        for nums, expected_unique in test_cases:
            with self.subTest(nums=nums):
                self.assert_remove_duplicates(
                    nums, len(expected_unique), expected_unique
                )


# ==================== 辅助测试函数 ====================


def run_basic_tests():
    """运行基础测试"""
    print("\n" + "=" * 60)
    print("基础功能测试")
    print("=" * 60)

    test_cases = [
        ([1, 1, 2], 2, [1, 2], "示例1"),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], 5, [0, 1, 2, 3, 4], "示例2"),
        ([], 0, [], "空数组"),
        ([1], 1, [1], "单元素"),
        ([1, 1, 1], 1, [1], "全相同"),
        ([1, 2, 3], 3, [1, 2, 3], "无重复"),
        ([1, 1, 2, 2, 3, 3], 3, [1, 2, 3], "多组重复"),
    ]

    functions = [
        ("remove_duplicates", remove_duplicates),
        ("remove_duplicates_alternative", remove_duplicates_alternative),
        ("remove_duplicates_set_approach", remove_duplicates_set_approach),
        ("remove_duplicates_optimized", remove_duplicates_optimized),
    ]

    for func_name, func in functions:
        print(f"\n测试函数: {func_name}")
        print("-" * 40)
        all_passed = True

        for nums, expected_k, expected_unique, description in test_cases:
            test_nums = nums.copy()
            k = func(test_nums)

            if k == expected_k and test_nums[:k] == expected_unique:
                print(f"  ✓ {description}: k={k}, 前{k}个={test_nums[:k]}")
            else:
                print(f"  ✗ {description}: 期望k={expected_k}, 实际k={k}")
                print(f"    期望前{expected_k}个={expected_unique}")
                print(f"    实际前{k}个={test_nums[:k]}")
                all_passed = False

        print(f"  结果: {'全部通过 ✓' if all_passed else '存在失败 ✗'}")


def visualize_process():
    """可视化展示删除重复元素的过程"""
    print("\n" + "=" * 60)
    print("删除重复元素过程可视化")
    print("=" * 60)

    test_cases = [
        [1, 1, 2, 2, 3, 3, 4],
        [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
        [1, 1, 1, 2, 2, 3],
        [1, 2, 3, 4, 5],
        [-1, -1, 0, 0, 1, 1, 2],
    ]

    for nums in test_cases:
        print(f"\n原始数组: {nums}")
        print("-" * 40)

        # 使用remove_duplicates方法演示
        test_nums = nums.copy()
        print("迭代过程:")

        k = 0
        for i, val in enumerate(test_nums):
            if i == 0:
                k = 1
                print(f"  初始:    [{', '.join(str(x) for x in test_nums)}], k={k}")
            elif val != test_nums[k - 1]:
                test_nums[k] = val
                k += 1
                print(
                    f"  发现新值 {val}: [{', '.join(str(x) for x in test_nums)}], k={k}"
                )

        print(f"\n最终结果:")
        print_array_state(test_nums, k)


def compare_methods():
    """比较四种方法的执行结果"""
    print("\n" + "=" * 60)
    print("四种方法结果对比")
    print("=" * 60)

    test_cases = [
        [1, 1, 2],
        [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
        [1, 1, 1, 1],
        [1, 2, 3, 4, 5],
        [1, 1, 2, 2, 3, 3, 4],
        [-1, -1, 0, 1, 1, 2],
        [1] * 10,
    ]

    functions = [
        ("原始双指针", remove_duplicates),
        ("last_unique", remove_duplicates_alternative),
        ("集合方法", remove_duplicates_set_approach),
        ("优化版本", remove_duplicates_optimized),
    ]

    for nums in test_cases:
        print(f"\n输入: {nums}")
        print("-" * 40)

        for name, func in functions:
            test_nums = nums.copy()
            k = func(test_nums)
            unique_part = test_nums[:k]
            print(f"  {name:12}: k={k}, 前{k}个={unique_part}")
            if k < len(test_nums):
                print(
                    f"              后{len(test_nums) - k}个=_{'_, _' * ((len(test_nums) - k) // 2)}"
                )


def performance_test():
    """性能测试"""
    print("\n" + "=" * 60)
    print("性能测试")
    print("=" * 60)

    import time

    sizes = [1000, 5000, 10000, 20000, 30000]
    functions = [
        ("原始双指针", remove_duplicates),
        ("last_unique", remove_duplicates_alternative),
        ("集合方法", remove_duplicates_set_approach),
        ("优化版本", remove_duplicates_optimized),
    ]

    for size in sizes:
        # 创建包含重复元素的数组
        nums = [i // 2 for i in range(size)]

        print(f"\n数组大小: {size}")
        print("-" * 40)

        for name, func in functions:
            test_nums = nums.copy()

            start = time.perf_counter()
            k = func(test_nums)
            end = time.perf_counter()

            elapsed = (end - start) * 1000  # 毫秒

            print(f"  {name:12} : {elapsed:8.3f} ms, k={k}")

        print(f"  理论唯一值数量: {size // 2 + 1}")


def edge_case_analysis():
    """边界条件分析"""
    print("\n" + "=" * 60)
    print("边界条件详细分析")
    print("=" * 60)

    edge_cases = [
        ("空数组", [], 0, []),
        ("单元素 [1]", [1], 1, [1]),
        ("两个相同 [1,1]", [1, 1], 1, [1]),
        ("两个不同 [1,2]", [1, 2], 2, [1, 2]),
        ("三个相同 [1,1,1]", [1, 1, 1], 1, [1]),
        ("开头重复 [1,1,1,2,3]", [1, 1, 1, 2, 3], 3, [1, 2, 3]),
        ("末尾重复 [1,2,3,3,3]", [1, 2, 3, 3, 3], 3, [1, 2, 3]),
        ("中间重复 [1,2,2,2,3]", [1, 2, 2, 2, 3], 3, [1, 2, 3]),
        ("全相同5个 [5,5,5,5,5]", [5, 5, 5, 5, 5], 1, [5]),
        ("负数重复 [-1,-1,0,0,1]", [-1, -1, 0, 0, 1], 3, [-1, 0, 1]),
        ("最小值重复 [-100,-100,-99]", [-100, -100, -99], 2, [-100, -99]),
        ("最大值重复 [99,100,100]", [99, 100, 100], 2, [99, 100]),
    ]

    for name, nums, expected_k, expected_unique in edge_cases:
        print(f"\n测试: {name}")
        print(f"  输入: {nums}")
        print(f"  期望: k={expected_k}, 唯一元素={expected_unique}")

        for func_name, func in [
            ("原始双指针", remove_duplicates),
            ("优化版本", remove_duplicates_optimized),
        ]:
            test_nums = nums.copy()
            k = func(test_nums)
            unique_part = test_nums[:k]
            status = "✓" if k == expected_k and unique_part == expected_unique else "✗"
            print(f"    {func_name:12}: k={k}, 前{k}个={unique_part} {status}")


# ==================== 主程序 ====================

if __name__ == "__main__":
    print("=" * 60)
    print("删除排序数组重复元素 - 完整测试套件")
    print("=" * 60)

    # 1. 基础功能测试
    run_basic_tests()

    # 2. 边界条件分析
    edge_case_analysis()

    # 3. 对比四种方法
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
    print("随机测试 (200个随机数组)")
    print("=" * 60)

    all_passed = True
    for i in range(200):
        # 生成随机排序数组
        length = random.randint(0, 100)
        if length == 0:
            nums = []
        else:
            nums = []
            for _ in range(length):
                if nums and random.random() < 0.3:  # 30%概率重复
                    nums.append(nums[-1])
                else:
                    nums.append(random.randint(-50, 50))
            nums.sort()

        # 计算期望结果
        expected_unique = []
        for val in nums:
            if not expected_unique or expected_unique[-1] != val:
                expected_unique.append(val)
        expected_k = len(expected_unique)

        # 测试所有方法
        for func in [
            remove_duplicates,
            remove_duplicates_alternative,
            remove_duplicates_set_approach,
            remove_duplicates_optimized,
        ]:
            test_nums = nums.copy()
            k = func(test_nums)

            if k != expected_k or test_nums[:k] != expected_unique:
                print(f"  ✗ 失败: {nums[:20]}...")
                print(f"    期望 k={expected_k}, 唯一={expected_unique[:10]}...")
                print(f"    实际 k={k}, 唯一={test_nums[:10]}...")
                all_passed = False
                break

        if not all_passed:
            break

        # 每50个打印一次进度
        if (i + 1) % 50 == 0:
            print(f"  已测试 {i + 1}/200 个随机数组...")

    if all_passed:
        print("  ✓ 所有随机测试通过")

    print("\n" + "=" * 60)
    print("所有测试完成！")
    print("=" * 60)
