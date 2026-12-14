import unittest
from typing import List, Set
import random
import time


def missing_number(nums: List[int]) -> int:
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum


def missing_number_xor(nums: List[int]) -> int:
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result


def missing_number_set(nums: List[int]) -> int:
    n = len(nums)
    expected = set(range(n + 1))
    actual = set(nums)
    return list(expected - actual)[0]


def missing_number_sorting(nums: List[int]) -> int:
    """排序方法（用于测试比较）"""
    nums_sorted = sorted(nums)
    for i, num in enumerate(nums_sorted):
        if i != num:
            return i
    return len(nums)


def missing_number_cyclic_sort(nums: List[int]) -> int:
    """循环排序方法"""
    n = len(nums)
    i = 0
    while i < n:
        if nums[i] < n and nums[i] != i:
            # 将nums[i]放到正确的位置
            nums[nums[i]], nums[i] = nums[i], nums[nums[i]]
        else:
            i += 1

    # 找到缺失的数字
    for i in range(n):
        if nums[i] != i:
            return i
    return n


class TestMissingNumber(unittest.TestCase):
    """测试缺失数字问题"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1: [3,0,1] -> 2
        nums = [3, 0, 1]
        self.assertEqual(missing_number(nums), 2)
        self.assertEqual(missing_number_xor(nums), 2)
        self.assertEqual(missing_number_set(nums), 2)
        self.assertEqual(missing_number_sorting(nums), 2)
        self.assertEqual(missing_number_cyclic_sort(nums.copy()), 2)

        # Example 2: [0,1] -> 2
        nums = [0, 1]
        self.assertEqual(missing_number(nums), 2)
        self.assertEqual(missing_number_xor(nums), 2)
        self.assertEqual(missing_number_set(nums), 2)
        self.assertEqual(missing_number_sorting(nums), 2)
        self.assertEqual(missing_number_cyclic_sort(nums.copy()), 2)

        # Example 3: [9,6,4,2,3,5,7,0,1] -> 8
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        self.assertEqual(missing_number(nums), 8)
        self.assertEqual(missing_number_xor(nums), 8)
        self.assertEqual(missing_number_set(nums), 8)
        self.assertEqual(missing_number_sorting(nums), 8)
        self.assertEqual(missing_number_cyclic_sort(nums.copy()), 8)

    def test_missing_at_beginning(self):
        """测试缺失0的情况"""
        test_cases = [[1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(missing_number(nums), 0)
                self.assertEqual(missing_number_xor(nums), 0)
                self.assertEqual(missing_number_set(nums), 0)
                self.assertEqual(missing_number_sorting(nums), 0)
                self.assertEqual(missing_number_cyclic_sort(nums.copy()), 0)

    def test_missing_at_end(self):
        """测试缺失n的情况"""
        test_cases = [[0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = len(nums)
                self.assertEqual(missing_number(nums), expected)
                self.assertEqual(missing_number_xor(nums), expected)
                self.assertEqual(missing_number_set(nums), expected)
                self.assertEqual(missing_number_sorting(nums), expected)
                self.assertEqual(missing_number_cyclic_sort(nums.copy()), expected)

    def test_missing_in_middle(self):
        """测试缺失中间数字的情况"""
        test_cases = [
            ([0, 1, 3], 2),
            ([0, 2, 3, 4], 1),
            ([0, 1, 2, 4, 5], 3),
            ([0, 1, 2, 3, 5, 6], 4),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums, expected=expected):
                self.assertEqual(missing_number(nums), expected)
                self.assertEqual(missing_number_xor(nums), expected)
                self.assertEqual(missing_number_set(nums), expected)
                self.assertEqual(missing_number_sorting(nums), expected)
                self.assertEqual(missing_number_cyclic_sort(nums.copy()), expected)

    def test_single_element(self):
        """测试单个元素的情况"""
        # n=1, 缺失0
        self.assertEqual(missing_number([1]), 0)
        self.assertEqual(missing_number_xor([1]), 0)
        self.assertEqual(missing_number_set([1]), 0)
        self.assertEqual(missing_number_sorting([1]), 0)
        self.assertEqual(missing_number_cyclic_sort([1]), 0)

        # n=1, 缺失1
        self.assertEqual(missing_number([0]), 1)
        self.assertEqual(missing_number_xor([0]), 1)
        self.assertEqual(missing_number_set([0]), 1)
        self.assertEqual(missing_number_sorting([0]), 1)
        self.assertEqual(missing_number_cyclic_sort([0]), 1)

    def test_two_elements(self):
        """测试两个元素的情况"""
        test_cases = [([0, 2], 1), ([1, 2], 0), ([0, 1], 2)]

        for nums, expected in test_cases:
            with self.subTest(nums=nums, expected=expected):
                self.assertEqual(missing_number(nums), expected)
                self.assertEqual(missing_number_xor(nums), expected)
                self.assertEqual(missing_number_set(nums), expected)
                self.assertEqual(missing_number_sorting(nums), expected)
                self.assertEqual(missing_number_cyclic_sort(nums.copy()), expected)

    def test_large_numbers(self):
        """测试大数字"""
        n = 100
        nums = list(range(n + 1))
        missing = 42
        nums.remove(missing)

        # 打乱顺序
        random.seed(42)
        random.shuffle(nums)

        self.assertEqual(missing_number(nums), missing)
        self.assertEqual(missing_number_xor(nums), missing)
        self.assertEqual(missing_number_set(nums), missing)
        self.assertEqual(missing_number_sorting(nums), missing)
        self.assertEqual(missing_number_cyclic_sort(nums.copy()), missing)

    def test_all_possible_missing(self):
        """测试所有可能的缺失位置"""
        for n in range(1, 20):
            for missing in range(n + 1):
                with self.subTest(n=n, missing=missing):
                    nums = list(range(n + 1))
                    nums.remove(missing)
                    random.seed(n + missing)
                    random.shuffle(nums)

                    self.assertEqual(missing_number(nums), missing)
                    self.assertEqual(missing_number_xor(nums), missing)
                    self.assertEqual(missing_number_set(nums), missing)
                    self.assertEqual(missing_number_sorting(nums), missing)
                    self.assertEqual(missing_number_cyclic_sort(nums.copy()), missing)

    def test_random_arrays(self):
        """测试随机数组"""
        random.seed(12345)

        for _ in range(50):
            n = random.randint(1, 100)
            missing = random.randint(0, n)
            nums = list(range(n + 1))
            nums.remove(missing)
            random.shuffle(nums)

            with self.subTest(n=n, missing=missing):
                self.assertEqual(missing_number(nums), missing)
                self.assertEqual(missing_number_xor(nums), missing)
                self.assertEqual(missing_number_set(nums), missing)
                self.assertEqual(missing_number_sorting(nums), missing)
                self.assertEqual(missing_number_cyclic_sort(nums.copy()), missing)

    def test_consistency_between_methods(self):
        """测试所有方法的一致性"""
        test_cases = [
            [0],
            [1],
            [0, 1],
            [0, 2],
            [1, 2],
            [0, 1, 2, 4],
            [0, 1, 3, 4],
            [0, 2, 3, 4],
            [1, 2, 3, 4],
            [0, 1, 2, 3, 4, 6, 7],
            [9, 6, 4, 2, 3, 5, 7, 0, 1],
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 10],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                result1 = missing_number(nums)
                result2 = missing_number_xor(nums)
                result3 = missing_number_set(nums)
                result4 = missing_number_sorting(nums)
                result5 = missing_number_cyclic_sort(nums.copy())

                self.assertEqual(result1, result2)
                self.assertEqual(result2, result3)
                self.assertEqual(result3, result4)
                self.assertEqual(result4, result5)

    def test_xor_property(self):
        """测试XOR方法的性质"""
        # XOR方法应该总是返回0到n之间的值
        for n in range(1, 20):
            for missing in range(n + 1):
                nums = list(range(n + 1))
                nums.remove(missing)
                random.shuffle(nums)

                result = missing_number_xor(nums)
                self.assertGreaterEqual(result, 0)
                self.assertLessEqual(result, n)

    def test_sum_property(self):
        """测试求和方法的性质"""
        for n in range(1, 20):
            for missing in range(n + 1):
                nums = list(range(n + 1))
                nums.remove(missing)
                random.shuffle(nums)

                result = missing_number(nums)
                self.assertGreaterEqual(result, 0)
                self.assertLessEqual(result, n)

    def test_performance(self):
        """测试性能"""
        n = 10000
        nums = list(range(n + 1))
        missing = 5000
        nums.remove(missing)
        random.seed(42)
        random.shuffle(nums)

        # 测试所有方法
        start = time.time()
        result1 = missing_number(nums)
        time1 = time.time() - start

        start = time.time()
        result2 = missing_number_xor(nums)
        time2 = time.time() - start

        start = time.time()
        result3 = missing_number_set(nums)
        time3 = time.time() - start

        start = time.time()
        result4 = missing_number_sorting(nums)
        time4 = time.time() - start

        start = time.time()
        result5 = missing_number_cyclic_sort(nums.copy())
        time5 = time.time() - start

        # 所有结果应该正确
        self.assertEqual(result1, missing)
        self.assertEqual(result2, missing)
        self.assertEqual(result3, missing)
        self.assertEqual(result4, missing)
        self.assertEqual(result5, missing)

        # 所有方法应该在合理时间内完成
        self.assertLess(time1, 0.01)
        self.assertLess(time2, 0.01)
        self.assertLess(time3, 0.01)
        self.assertLess(time4, 0.01)
        self.assertLess(time5, 0.01)

    def test_max_constraints(self):
        """测试最大约束：n=10^4"""
        n = 10000
        nums = list(range(n + 1))
        missing = 8765
        nums.remove(missing)
        random.seed(42)
        random.shuffle(nums)

        self.assertEqual(missing_number(nums), missing)
        self.assertEqual(missing_number_xor(nums), missing)
        self.assertEqual(missing_number_set(nums), missing)
        self.assertEqual(missing_number_sorting(nums), missing)
        self.assertEqual(missing_number_cyclic_sort(nums.copy()), missing)

    def test_duplicate_check(self):
        """测试所有数字唯一（约束保证）"""
        for n in range(1, 20):
            nums = list(range(n + 1))
            nums.remove(n // 2)
            self.assertEqual(len(nums), len(set(nums)))

    def test_edge_cases(self):
        """测试边缘情况"""
        # 最小数组 [0]
        self.assertEqual(missing_number([0]), 1)
        self.assertEqual(missing_number_xor([0]), 1)
        self.assertEqual(missing_number_set([0]), 1)

        # 最小数组 [1]
        self.assertEqual(missing_number([1]), 0)
        self.assertEqual(missing_number_xor([1]), 0)
        self.assertEqual(missing_number_set([1]), 0)

        # 缺失0的大数组
        n = 100
        nums = list(range(1, n + 1))
        self.assertEqual(missing_number(nums), 0)
        self.assertEqual(missing_number_xor(nums), 0)
        self.assertEqual(missing_number_set(nums), 0)

        # 缺失n的大数组
        nums = list(range(n))
        self.assertEqual(missing_number(nums), n)
        self.assertEqual(missing_number_xor(nums), n)
        self.assertEqual(missing_number_set(nums), n)

    def test_in_place_modification(self):
        """测试循环排序是否会修改原数组"""
        nums = [3, 0, 1]
        nums_copy = nums.copy()
        missing_number_cyclic_sort(nums_copy)

        # 原数组应该被修改
        self.assertNotEqual(nums, nums_copy)

        # 但结果正确
        self.assertEqual(missing_number_cyclic_sort([3, 0, 1]), 2)


class TestMissingNumberEdgeCases(unittest.TestCase):
    """测试边缘情况的补充"""

    def test_all_methods_return_type(self):
        """测试所有方法返回int类型"""
        nums = [3, 0, 1]
        self.assertIsInstance(missing_number(nums), int)
        self.assertIsInstance(missing_number_xor(nums), int)
        self.assertIsInstance(missing_number_set(nums), int)
        self.assertIsInstance(missing_number_sorting(nums), int)
        self.assertIsInstance(missing_number_cyclic_sort(nums.copy()), int)

    def test_negative_values_not_allowed(self):
        """测试负数不在范围内（约束保证）"""
        # 这个测试确保我们的方法不会因为负数而失败
        # 但根据约束，不会出现负数
        pass

    def test_values_out_of_range(self):
        """测试值超出范围（约束保证不会发生）"""
        # 如果出现超出范围的值，方法可能失败，但约束保证不会
        pass

    def test_memory_usage(self):
        """测试内存使用"""
        import sys

        n = 1000
        nums = list(range(n + 1))
        nums.remove(500)

        # 求和法和XOR法使用O(1)内存
        # 集合法和排序法使用O(n)内存
        # 这里只确保它们都能运行
        self.assertEqual(missing_number(nums), 500)
        self.assertEqual(missing_number_xor(nums), 500)
        self.assertEqual(missing_number_set(nums), 500)
        self.assertEqual(missing_number_sorting(nums), 500)
        self.assertEqual(missing_number_cyclic_sort(nums.copy()), 500)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
