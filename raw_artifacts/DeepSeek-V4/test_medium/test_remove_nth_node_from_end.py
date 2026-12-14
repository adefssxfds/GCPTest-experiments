import unittest
from typing import List
import itertools


class Solution(object):
    def permute(self, nums):
        if len(nums) == 0:
            return []
        if len(nums) == 1:
            return [nums]

        result = []
        for index in range(len(nums)):
            for p in self.permute(nums[0:index] + nums[index + 1 :]):
                result.append([nums[index]] + p)

        return result


class TestPermute(unittest.TestCase):
    """测试全排列功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: nums = [1,2,3]"""
        nums = [1, 2, 3]
        expected = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        result = self.solution.permute(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example_2(self):
        """测试示例2: nums = [0,1]"""
        nums = [0, 1]
        expected = [[0, 1], [1, 0]]
        result = self.solution.permute(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example_3(self):
        """测试示例3: nums = [1]"""
        nums = [1]
        expected = [[1]]
        result = self.solution.permute(nums)
        self.assertEqual(result, expected)

    def test_empty_array(self):
        """测试空数组"""
        nums = []
        expected = []
        result = self.solution.permute(nums)
        self.assertEqual(result, expected)

    def test_two_elements(self):
        """测试两个元素"""
        test_cases = [
            ([1, 2], [[1, 2], [2, 1]]),
            ([0, 1], [[0, 1], [1, 0]]),
            ([-1, 1], [[-1, 1], [1, -1]]),
            ([5, 6], [[5, 6], [6, 5]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.permute(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_three_elements(self):
        """测试三个元素"""
        test_cases = [
            ([1, 2, 3], 6),
            ([0, 1, 2], 6),
            ([1, -1, 2], 6),
            ([5, 10, 15], 6),
        ]

        for nums, expected_count in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.permute(nums)
                self.assertEqual(len(result), expected_count)
                # 验证所有排列都是唯一的
                self.assertEqual(len(set(tuple(p) for p in result)), expected_count)
                # 验证每个排列都包含相同的元素
                for perm in result:
                    self.assertEqual(sorted(perm), sorted(nums))

    def test_four_elements(self):
        """测试四个元素"""
        nums = [1, 2, 3, 4]
        result = self.solution.permute(nums)
        expected_count = 24  # 4!
        self.assertEqual(len(result), expected_count)

        # 验证所有排列都是唯一的
        self.assertEqual(len(set(tuple(p) for p in result)), expected_count)

        # 验证每个排列都包含相同的元素
        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))

    def test_five_elements(self):
        """测试五个元素"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.permute(nums)
        expected_count = 120  # 5!
        self.assertEqual(len(result), expected_count)

        # 验证所有排列都是唯一的
        self.assertEqual(len(set(tuple(p) for p in result)), expected_count)

        # 验证每个排列都包含相同的元素
        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))

    def test_six_elements(self):
        """测试六个元素（最大长度）"""
        nums = [1, 2, 3, 4, 5, 6]
        result = self.solution.permute(nums)
        expected_count = 720  # 6!
        self.assertEqual(len(result), expected_count)

        # 验证所有排列都是唯一的
        self.assertEqual(len(set(tuple(p) for p in result)), expected_count)

        # 验证每个排列都包含相同的元素
        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))

    def test_negative_numbers(self):
        """测试负数"""
        test_cases = [
            ([-1, -2, -3], 6),
            ([0, -1, -2], 6),
            ([1, -1, 0], 6),
            ([-5, -10, -15], 6),
        ]

        for nums, expected_count in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.permute(nums)
                self.assertEqual(len(result), expected_count)
                for perm in result:
                    self.assertEqual(sorted(perm), sorted(nums))

    def test_boundary_values(self):
        """测试边界值（-10 和 10）"""
        nums = [-10, 0, 10]
        result = self.solution.permute(nums)
        expected_count = 6
        self.assertEqual(len(result), expected_count)
        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))

    def test_all_unique(self):
        """测试所有排列都是唯一的"""
        nums = [1, 2, 3, 4]
        result = self.solution.permute(nums)

        # 转换为元组集合去重
        unique_permutations = set(tuple(p) for p in result)
        self.assertEqual(len(unique_permutations), len(result))

    def test_order_independence(self):
        """测试返回顺序可以任意"""
        nums = [1, 2, 3]
        expected = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        result = self.solution.permute(nums)
        # 排序后比较，因为顺序不重要
        self.assertEqual(sorted(result), sorted(expected))

    def test_compare_with_itertools(self):
        """测试与itertools.permutations的结果比较"""
        import itertools

        test_cases = [
            [1, 2, 3],
            [0, 1, 2, 3],
            [1, -1, 2],
            [5, 10, 15, 20],
            [1, 2, 3, 4, 5],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted([list(p) for p in itertools.permutations(nums)])
                result = sorted(self.solution.permute(nums))
                self.assertEqual(result, expected)

    def test_result_length(self):
        """测试结果长度正确性"""
        test_cases = [
            (1, 1),
            (2, 2),
            (3, 6),
            (4, 24),
            (5, 120),
            (6, 720),
        ]

        for length, expected_count in test_cases:
            nums = list(range(1, length + 1))
            result = self.solution.permute(nums)
            self.assertEqual(len(result), expected_count)

    def test_elements_preserved(self):
        """测试每个排列的元素都被保留"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.permute(nums)

        for perm in result:
            self.assertEqual(len(perm), len(nums))
            self.assertEqual(set(perm), set(nums))
            self.assertEqual(sorted(perm), sorted(nums))

    def test_no_duplicates_in_results(self):
        """测试结果中没有重复的排列"""
        nums = [1, 2, 3]
        result = self.solution.permute(nums)

        seen = set()
        for perm in result:
            perm_tuple = tuple(perm)
            self.assertNotIn(perm_tuple, seen)
            seen.add(perm_tuple)

    def test_large_values(self):
        """测试大数值"""
        nums = [10, 9, 8, 7, 6]
        result = self.solution.permute(nums)
        expected_count = 120
        self.assertEqual(len(result), expected_count)

        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))

    def test_small_values(self):
        """测试小数值"""
        nums = [-5, -4, -3, -2, -1]
        result = self.solution.permute(nums)
        expected_count = 120
        self.assertEqual(len(result), expected_count)

        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))


class TestPermuteEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        nums = [1]
        result = self.solution.permute(nums)
        self.assertEqual(result, [[1]])

    def test_maximum_length(self):
        """测试最大长度（6）"""
        nums = [1, 2, 3, 4, 5, 6]
        result = self.solution.permute(nums)
        self.assertEqual(len(result), 720)

    def test_single_element_different_values(self):
        """测试单个元素的不同值"""
        test_values = [0, 5, -5, 10, -10, 100]
        for val in test_values:
            nums = [val]
            result = self.solution.permute(nums)
            self.assertEqual(result, [[val]])

    def test_two_elements_different_order(self):
        """测试两个元素的不同顺序"""
        test_cases = [
            ([1, 2], [[1, 2], [2, 1]]),
            ([2, 1], [[2, 1], [1, 2]]),
            ([0, 5], [[0, 5], [5, 0]]),
            ([-1, 1], [[-1, 1], [1, -1]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.permute(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_negative_and_positive(self):
        """测试正负数混合"""
        nums = [-2, -1, 0, 1, 2]
        result = self.solution.permute(nums)
        expected_count = 120
        self.assertEqual(len(result), expected_count)

        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))

    def test_all_same_abs_values(self):
        """测试绝对值相同但符号不同的情况"""
        nums = [-1, 1, 2]
        result = self.solution.permute(nums)
        expected_count = 6
        self.assertEqual(len(result), expected_count)

        for perm in result:
            self.assertEqual(sorted(perm), sorted(nums))


class TestPermutePerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_6_elements(self):
        """测试6个元素的性能（最大输入）"""
        import time

        nums = [1, 2, 3, 4, 5, 6]

        start = time.time()
        result = self.solution.permute(nums)
        elapsed = time.time() - start

        self.assertEqual(len(result), 720)
        self.assertLess(elapsed, 1.0)  # 应该在1秒内完成

    def test_performance_5_elements(self):
        """测试5个元素的性能"""
        import time

        nums = [1, 2, 3, 4, 5]

        start = time.time()
        result = self.solution.permute(nums)
        elapsed = time.time() - start

        self.assertEqual(len(result), 120)
        self.assertLess(elapsed, 0.5)  # 应该在0.5秒内完成

    def test_performance_4_elements(self):
        """测试4个元素的性能"""
        import time

        nums = [1, 2, 3, 4]

        start = time.time()
        result = self.solution.permute(nums)
        elapsed = time.time() - start

        self.assertEqual(len(result), 24)
        self.assertLess(elapsed, 0.1)  # 应该在0.1秒内完成

    def test_performance_comparison(self):
        """性能比较"""
        import time

        nums = [1, 2, 3, 4, 5, 6]

        # 测试递归方法
        start = time.time()
        result1 = self.solution.permute(nums)
        recursive_time = time.time() - start

        # 测试itertools方法
        import itertools

        start = time.time()
        result2 = [list(p) for p in itertools.permutations(nums)]
        itertools_time = time.time() - start

        # 两种方法应该产生相同的结果
        self.assertEqual(sorted(result1), sorted(result2))

        print(f"Recursive time: {recursive_time:.6f}s")
        print(f"Itertools time: {itertools_time:.6f}s")

        # 两种方法都应该在合理时间内完成
        self.assertLess(recursive_time, 1.0)
        self.assertLess(itertools_time, 1.0)


class TestPermuteComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_permutations_of_4_elements(self):
        """测试4个元素的所有排列"""
        nums = [1, 2, 3, 4]
        result = self.solution.permute(nums)

        # 所有排列应该是唯一的
        unique_perms = set(tuple(p) for p in result)
        self.assertEqual(len(unique_perms), 24)

        # 每个排列都应该包含所有元素
        for perm in result:
            self.assertEqual(set(perm), {1, 2, 3, 4})

    def test_repeated_calls(self):
        """测试多次调用"""
        nums = [1, 2, 3]

        # 第一次调用
        result1 = self.solution.permute(nums)
        # 第二次调用应该产生相同的结果
        result2 = self.solution.permute(nums)

        self.assertEqual(sorted(result1), sorted(result2))

    def test_independence_of_input(self):
        """测试不修改输入数组"""
        nums = [1, 2, 3]
        original = nums.copy()
        self.solution.permute(nums)
        # 输入数组应该保持不变
        self.assertEqual(nums, original)

    def test_all_elements_unique(self):
        """测试所有元素都是唯一的（约束保证）"""
        # 这个测试主要验证算法正确处理唯一元素
        nums = [1, 2, 3, 4, 5]
        result = self.solution.permute(nums)

        # 所有排列应该是唯一的
        unique_perms = set(tuple(p) for p in result)
        self.assertEqual(len(unique_perms), len(result))

    def test_return_type(self):
        """测试返回类型"""
        nums = [1, 2, 3]
        result = self.solution.permute(nums)

        self.assertIsInstance(result, list)
        for perm in result:
            self.assertIsInstance(perm, list)
            for num in perm:
                self.assertIsInstance(num, int)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
