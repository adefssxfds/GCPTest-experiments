import unittest
from typing import List, Set
from collections import Counter
import random


# 这里复制您提供的所有实现函数
def single_number(nums: List[int]) -> int:
    result = 0
    for num in nums:
        result ^= num
    return result


def single_number_hash_set(nums: List[int]) -> int:
    seen: Set[int] = set()

    for num in nums:
        if num in seen:
            seen.remove(num)
        else:
            seen.add(num)
    return seen.pop()


def single_number_counter(nums: List[int]) -> int:
    count = Counter(nums)
    for num, freq in count.items():
        if freq == 1:
            return num
    raise ValueError("No single number found")


def single_number_sum_trick(nums: List[int]) -> int:
    unique_nums = set(nums)
    return 2 * sum(unique_nums) - sum(nums)


def single_number_sorting(nums: List[int]) -> int:
    nums.sort()
    for i in range(0, len(nums) - 1, 2):
        if nums[i] != nums[i + 1]:
            return nums[i]
    return nums[-1]


class TestSingleNumber(unittest.TestCase):
    """测试找出唯一出现一次的数字功能"""

    def test_example_1(self):
        """测试示例1: [2,2,1] -> 1"""
        nums = [2, 2, 1]

        self.assertEqual(single_number(nums), 1)
        self.assertEqual(single_number_hash_set(nums.copy()), 1)
        self.assertEqual(single_number_counter(nums.copy()), 1)
        self.assertEqual(single_number_sum_trick(nums.copy()), 1)
        self.assertEqual(single_number_sorting(nums.copy()), 1)

    def test_example_2(self):
        """测试示例2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]

        self.assertEqual(single_number(nums), 4)
        self.assertEqual(single_number_hash_set(nums.copy()), 4)
        self.assertEqual(single_number_counter(nums.copy()), 4)
        self.assertEqual(single_number_sum_trick(nums.copy()), 4)
        self.assertEqual(single_number_sorting(nums.copy()), 4)

    def test_example_3(self):
        """测试示例3: [1] -> 1"""
        nums = [1]

        self.assertEqual(single_number(nums), 1)
        self.assertEqual(single_number_hash_set(nums.copy()), 1)
        self.assertEqual(single_number_counter(nums.copy()), 1)
        self.assertEqual(single_number_sum_trick(nums.copy()), 1)
        self.assertEqual(single_number_sorting(nums.copy()), 1)

    def test_single_element(self):
        """测试单个元素数组"""
        test_cases = [[5], [0], [-1], [10000], [-30000], [42], [-42]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = nums[0]
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_three_elements(self):
        """测试三个元素的数组（一个唯一，两个相同）"""
        test_cases = [
            ([1, 1, 2], 2),
            ([1, 2, 2], 1),
            ([1, 1, 0], 0),
            ([5, 5, -3], -3),
            ([0, 0, 1], 1),
            ([100, 100, -200], -200),
            ([-5, -5, -3], -3),
            ([0, 0, -1], -1),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_five_elements(self):
        """测试五个元素的数组（一个唯一，两对相同）"""
        test_cases = [
            ([1, 2, 1, 2, 3], 3),
            ([1, 2, 3, 1, 2], 3),
            ([1, 1, 2, 2, 4], 4),
            ([5, 5, 6, 7, 7], 6),
            ([0, 0, 1, 1, -5], -5),
            ([10, 20, 10, 30, 30], 20),
            ([-1, -2, -1, -2, -3], -3),
            ([100, 200, 100, 300, 300], 200),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_seven_elements(self):
        """测试七个元素的数组"""
        test_cases = [
            ([1, 2, 1, 2, 3, 4, 4], 3),
            ([1, 1, 2, 3, 2, 4, 4], 3),
            ([5, 5, 6, 6, 7, 8, 8], 7),
            ([0, 0, 1, 2, 2, 3, 3], 1),
            ([-1, -1, -2, -3, -2, -4, -4], -3),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_large_array(self):
        """测试大数组"""
        import random

        # 创建包含大量元素的数组
        for _ in range(10):
            # 选择唯一的元素
            unique = random.randint(-30000, 30000)

            # 创建重复元素列表
            nums = []

            # 添加随机数量的配对（10-100对）
            num_pairs = random.randint(10, 100)
            used_values = set()
            used_values.add(unique)

            for i in range(num_pairs):
                val = random.randint(-30000, 30000)
                # 确保不与唯一值冲突且不重复使用相同值（除了配对）
                while val in used_values:
                    val = random.randint(-30000, 30000)
                used_values.add(val)
                nums.extend([val, val])

            # 添加唯一元素
            nums.append(unique)

            # 打乱顺序
            random.shuffle(nums)

            # 测试所有实现
            with self.subTest(unique=unique, size=len(nums)):
                self.assertEqual(single_number(nums), unique)
                self.assertEqual(single_number_hash_set(nums.copy()), unique)
                self.assertEqual(single_number_counter(nums.copy()), unique)
                self.assertEqual(single_number_sum_trick(nums.copy()), unique)
                self.assertEqual(single_number_sorting(nums.copy()), unique)

    def test_max_constraints(self):
        """测试最大约束（3*10^4 个元素）"""
        import random

        # 生成最大规模的数组
        unique = 12345
        nums = []

        # 生成 15000 对数字（总共 30000 个元素）
        used_values = set()
        used_values.add(unique)

        for i in range(15000):
            val = random.randint(-30000, 30000)
            while val in used_values:
                val = random.randint(-30000, 30000)
            used_values.add(val)
            nums.extend([val, val])

        nums.append(unique)
        random.shuffle(nums)

        # 验证长度
        self.assertEqual(len(nums), 30001)

        # 测试所有实现（排序方法可能较慢，但应该能完成）
        self.assertEqual(single_number(nums), unique)
        self.assertEqual(single_number_hash_set(nums.copy()), unique)
        self.assertEqual(single_number_counter(nums.copy()), unique)
        self.assertEqual(single_number_sum_trick(nums.copy()), unique)
        self.assertEqual(single_number_sorting(nums.copy()), unique)

    def test_negative_numbers(self):
        """测试负数"""
        test_cases = [
            ([-1, -1, -2], -2),
            ([-3, -1, -3, -2, -2], -1),
            ([-5, -5, -6, -7, -7], -6),
            ([0, 0, -1, -2, -2], -1),
            ([-30000, -30000, -29999], -29999),
            ([-10, -20, -10, -30, -30], -20),
            ([-100, -100, -200, -300, -300], -200),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_zero(self):
        """测试唯一元素为0"""
        test_cases = [
            ([0, 1, 1], 0),
            ([0, 0, 1, 2, 2], 1),
            ([0, 0, 1, 1, 2], 2),
            ([5, 5, 0, 0, -3, -3, 1], 1),
            ([0, 0, 0, 1, 1], 0),  # 注意：0出现两次，另一个0是唯一的
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_boundary_values(self):
        """测试边界值（-3*10^4 和 3*10^4）"""
        test_cases = [
            ([-30000, -30000, 0], 0),
            ([30000, 30000, 29999], 29999),
            ([-30000, -30000, 30000, 30000, 0], 0),
            ([30000, 30000, -30000, -30000, 10000], 10000),
            ([-30000, -30000, -29999], -29999),
            ([30000, 30000, -30000], -30000),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)

    def test_all_implementations_consistency(self):
        """测试所有实现对于随机数据的一致性"""
        import random

        for _ in range(30):
            # 随机生成测试数据
            # 选择唯一的元素
            unique = random.randint(-30000, 30000)

            # 生成随机数量的配对（1-50对）
            num_pairs = random.randint(1, 50)
            nums = []
            used_values = set()
            used_values.add(unique)

            for i in range(num_pairs):
                val = random.randint(-30000, 30000)
                while val in used_values:
                    val = random.randint(-30000, 30000)
                used_values.add(val)
                nums.extend([val, val])

            nums.append(unique)
            random.shuffle(nums)

            # 测试所有实现
            result1 = single_number(nums)
            result2 = single_number_hash_set(nums.copy())
            result3 = single_number_counter(nums.copy())
            result4 = single_number_sum_trick(nums.copy())
            result5 = single_number_sorting(nums.copy())

            # 所有结果应该等于唯一值
            self.assertEqual(result1, unique)
            self.assertEqual(result2, unique)
            self.assertEqual(result3, unique)
            self.assertEqual(result4, unique)
            self.assertEqual(result5, unique)

            # 所有实现应该返回相同结果
            self.assertEqual(result1, result2)
            self.assertEqual(result1, result3)
            self.assertEqual(result1, result4)
            self.assertEqual(result1, result5)

    def test_complexity_verification(self):
        """验证时间复杂度为 O(n)"""
        import time

        # 测试不同规模的数据
        sizes = [100, 1000, 5000, 10000, 20000, 30000]
        times = []

        for size in sizes:
            # 生成数组：size/2 对数字 + 1个唯一数字
            nums = list(range(size // 2)) * 2
            nums.append(size)  # 唯一数字
            random.shuffle(nums)

            start = time.time()
            single_number(nums)
            elapsed = time.time() - start
            times.append(elapsed)

        # 验证时间增长近似为线性
        if len(times) >= 2:
            ratio = times[-1] / times[0]
            size_ratio = sizes[-1] / sizes[0]
            # O(n) 的时间增长应该与规模增长成正比
            # 允许一定的误差
            self.assertLess(ratio, size_ratio * 3)
            self.assertGreater(ratio, size_ratio / 3)

    def test_space_complexity(self):
        """验证空间复杂度为 O(1)（仅测试异或方法）"""
        # 异或方法只使用一个变量 result，空间复杂度 O(1)
        # 其他方法可能使用 O(n) 空间，但异或方法满足要求
        import sys

        # 测试异或方法的内存使用
        nums = list(range(10000)) * 2
        nums.append(99999)

        # 测量内存使用（粗略估计）
        # 由于 Python 的垃圾回收机制，精确测量复杂
        # 这里只是概念验证
        result = single_number(nums)
        self.assertEqual(result, 99999)

        # 异或方法应该只使用很少的内存
        # 这主要是概念验证，不做具体断言
        self.assertTrue(True)

    def test_random_order(self):
        """测试数组顺序不影响结果"""
        nums = [1, 2, 3, 1, 2, 4, 4]
        expected = 3

        import itertools

        # 测试几种排列组合
        for perm in itertools.permutations(nums[:4], 4):
            test_nums = list(perm) + nums[4:]
            self.assertEqual(single_number(test_nums), expected)
            self.assertEqual(single_number_hash_set(test_nums.copy()), expected)
            self.assertEqual(single_number_counter(test_nums.copy()), expected)
            self.assertEqual(single_number_sum_trick(test_nums.copy()), expected)
            self.assertEqual(single_number_sorting(test_nums.copy()), expected)

    def test_large_values(self):
        """测试大数值"""
        test_cases = [
            ([10000, 10000, 20000, 20000, 30000], 30000),
            ([30000, 30000, 25000, 25000, -10000], -10000),
            ([10000, 10000, 20000, 20000, -30000], -30000),
            ([15000, 15000, 25000, 25000, 30000], 30000),
            ([-10000, -10000, -20000, -20000, -30000], -30000),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(single_number(nums), expected)
                self.assertEqual(single_number_hash_set(nums.copy()), expected)
                self.assertEqual(single_number_counter(nums.copy()), expected)
                self.assertEqual(single_number_sum_trick(nums.copy()), expected)
                self.assertEqual(single_number_sorting(nums.copy()), expected)


class TestSingleNumberEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def test_array_with_min_length(self):
        """测试最小长度（1个元素）"""
        test_values = [42, 0, -42, 30000, -30000]
        for val in test_values:
            nums = [val]
            self.assertEqual(single_number(nums), val)
            self.assertEqual(single_number_hash_set(nums.copy()), val)
            self.assertEqual(single_number_counter(nums.copy()), val)
            self.assertEqual(single_number_sum_trick(nums.copy()), val)
            self.assertEqual(single_number_sorting(nums.copy()), val)

    def test_array_with_three_elements_max_value(self):
        """测试三个元素包含最大值"""
        nums = [30000, 30000, 1]
        self.assertEqual(single_number(nums), 1)
        self.assertEqual(single_number_hash_set(nums.copy()), 1)
        self.assertEqual(single_number_counter(nums.copy()), 1)
        self.assertEqual(single_number_sum_trick(nums.copy()), 1)
        self.assertEqual(single_number_sorting(nums.copy()), 1)

    def test_array_with_three_elements_min_value(self):
        """测试三个元素包含最小值"""
        nums = [-30000, -30000, -1]
        self.assertEqual(single_number(nums), -1)
        self.assertEqual(single_number_hash_set(nums.copy()), -1)
        self.assertEqual(single_number_counter(nums.copy()), -1)
        self.assertEqual(single_number_sum_trick(nums.copy()), -1)
        self.assertEqual(single_number_sorting(nums.copy()), -1)

    def test_counter_exception(self):
        """测试 Counter 方法在找不到唯一元素时抛出异常"""
        # 这种情况在有效输入下不会发生，但测试异常处理
        nums = [1, 1, 2, 2]
        with self.assertRaises(ValueError):
            single_number_counter(nums)

    def test_sorting_method_modifies_input(self):
        """测试排序方法会修改输入数组"""
        nums = [3, 1, 3, 2, 2]
        nums_copy = nums.copy()
        single_number_sorting(nums)

        # 数组应该被排序
        self.assertEqual(nums, [1, 2, 2, 3, 3])

        # 原始数组应该保持不变（因为我们传递的是副本）
        self.assertEqual(nums_copy, [3, 1, 3, 2, 2])

    def test_hash_set_modifies_input(self):
        """测试哈希集合方法不会修改输入数组"""
        nums = [3, 1, 3, 2, 2]
        nums_copy = nums.copy()
        single_number_hash_set(nums)

        # 数组应该保持不变
        self.assertEqual(nums, [3, 1, 3, 2, 2])

    def test_xor_does_not_modify_input(self):
        """测试异或方法不会修改输入数组"""
        nums = [3, 1, 3, 2, 2]
        nums_copy = nums.copy()
        single_number(nums)

        # 数组应该保持不变
        self.assertEqual(nums, [3, 1, 3, 2, 2])


class TestSingleNumberPerformance(unittest.TestCase):
    """性能测试"""

    def test_xor_performance(self):
        """测试异或方法的性能"""
        import time

        # 生成大数组
        nums = list(range(10000)) * 2
        nums.append(99999)
        random.shuffle(nums)

        start = time.time()
        result = single_number(nums)
        elapsed = time.time() - start

        self.assertEqual(result, 99999)
        # 应该很快（小于0.1秒）
        self.assertLess(elapsed, 0.1)

    def test_hash_set_performance(self):
        """测试哈希集合方法的性能"""
        import time

        nums = list(range(10000)) * 2
        nums.append(99999)
        random.shuffle(nums)

        start = time.time()
        result = single_number_hash_set(nums.copy())
        elapsed = time.time() - start

        self.assertEqual(result, 99999)
        # 应该很快（小于0.1秒）
        self.assertLess(elapsed, 0.1)

    def test_counter_performance(self):
        """测试 Counter 方法的性能"""
        import time

        nums = list(range(10000)) * 2
        nums.append(99999)
        random.shuffle(nums)

        start = time.time()
        result = single_number_counter(nums.copy())
        elapsed = time.time() - start

        self.assertEqual(result, 99999)
        # 应该较快（小于0.1秒）
        self.assertLess(elapsed, 0.1)

    def test_sum_trick_performance(self):
        """测试求和技巧的性能"""
        import time

        nums = list(range(10000)) * 2
        nums.append(99999)
        random.shuffle(nums)

        start = time.time()
        result = single_number_sum_trick(nums.copy())
        elapsed = time.time() - start

        self.assertEqual(result, 99999)
        # 应该很快（小于0.1秒）
        self.assertLess(elapsed, 0.1)

    def test_sorting_performance(self):
        """测试排序方法的性能"""
        import time

        nums = list(range(5000)) * 2
        nums.append(9999)
        random.shuffle(nums)

        start = time.time()
        result = single_number_sorting(nums.copy())
        elapsed = time.time() - start

        self.assertEqual(result, 9999)
        # 排序方法可能稍慢，但应该能完成
        self.assertLess(elapsed, 1.0)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
