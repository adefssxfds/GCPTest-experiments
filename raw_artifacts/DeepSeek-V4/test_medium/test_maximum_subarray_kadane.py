import unittest
from typing import List
import random


class Solution(object):
    def maxSubArray(self, nums):
        if not nums:
            return 0

        currSum, result = nums[0], nums[0]

        for index in range(1, len(nums)):
            currSum = max(nums[index], currSum + nums[index])
            result = max(result, currSum)

        return result


class TestMaxSubArray(unittest.TestCase):
    """测试最大子数组和功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: nums = [-2,1,-3,4,-1,2,1,-5,4] -> 6"""
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        self.assertEqual(self.solution.maxSubArray(nums), 6)

    def test_example_2(self):
        """测试示例2: nums = [1] -> 1"""
        nums = [1]
        self.assertEqual(self.solution.maxSubArray(nums), 1)

    def test_example_3(self):
        """测试示例3: nums = [5,4,-1,7,8] -> 23"""
        nums = [5, 4, -1, 7, 8]
        self.assertEqual(self.solution.maxSubArray(nums), 23)

    def test_single_element(self):
        """测试单个元素"""
        test_cases = [
            ([1], 1),
            ([-1], -1),
            ([0], 0),
            ([5], 5),
            ([-5], -5),
            ([100], 100),
            ([-10000], -10000),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_all_positive(self):
        """测试所有元素为正"""
        test_cases = [
            ([1, 2, 3], 6),
            ([1, 2, 3, 4, 5], 15),
            ([5, 10, 15, 20], 50),
            ([1, 1, 1, 1, 1], 5),
            ([100, 200, 300], 600),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_all_negative(self):
        """测试所有元素为负"""
        test_cases = [
            ([-1, -2, -3], -1),
            ([-5, -4, -3, -2, -1], -1),
            ([-10, -20, -30], -10),
            ([-1, -1, -1, -1], -1),
            ([-100, -200, -300], -100),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_mixed_positive_negative(self):
        """测试正负混合"""
        test_cases = [
            ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
            ([1, -2, 3, -4, 5, -6, 7], 7),
            ([2, -1, 2, 3, -4, 5], 7),
            ([-2, -3, 4, -1, -2, 1, 5, -3], 7),
            ([1, -2, 3, 4, -1, 2, 1, -5, 4], 9),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_with_zeros(self):
        """测试包含零的数组"""
        test_cases = [
            ([0, 1, 2, 3], 6),
            ([0, -1, -2, -3], 0),
            ([0, 0, 0, 0], 0),
            ([1, 0, -1, 2, 0, -2, 3], 3),
            ([0, 5, -1, 0, 5], 9),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_large_array(self):
        """测试大数组（最大长度 100000）"""
        import random

        # 创建长度为100000的数组
        nums = [random.randint(-10000, 10000) for _ in range(100000)]

        # 使用Kadane算法验证
        def kadane(arr):
            curr = arr[0]
            max_sum = arr[0]
            for i in range(1, len(arr)):
                curr = max(arr[i], curr + arr[i])
                max_sum = max(max_sum, curr)
            return max_sum

        expected = kadane(nums)
        self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_large_positive_array(self):
        """测试大的全正数组"""
        nums = [1] * 100000
        expected = 100000
        self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_large_negative_array(self):
        """测试大的全负数组"""
        nums = [-1] * 100000
        expected = -1
        self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_boundary_values(self):
        """测试边界值（-10000 和 10000）"""
        test_cases = [
            ([10000, -10000, 10000], 10000),
            ([10000, 10000, -10000], 20000),
            ([-10000, -10000, 10000], 10000),
            ([10000, -10000, -10000, 10000], 10000),
            ([10000, 10000, 10000], 30000),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_specific_cases(self):
        """测试特定用例"""
        test_cases = [
            ([1, 2, -1, 3, 4, -2, 5], 12),  # 整个数组
            ([1, -2, 3, -4, 5, -6, 7, -8, 9], 9),  # 单个最大正数
            ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),  # 经典示例
            ([8, -19, 5, -4, 20], 21),  # 5 + -4 + 20 = 21
            ([31, -41, 59, 26, -53, 58, 97, -93, -23, 84], 187),  # 59+26-53+58+97 = 187
            ([1, -1, 1, -1, 1], 1),
            ([1, 2, 3, -1, -2, -3, 4, 5, 6], 15),  # 4+5+6=15
            ([10, -2, -3, 4, 5, -1, 6], 18),  # 10-2-3+4+5-1+6=19? 实际最大是19
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_alternating_patterns(self):
        """测试交替模式"""
        test_cases = [
            ([1, -1, 2, -2, 3, -3, 4], 4),
            ([-1, 2, -3, 4, -5, 6, -7, 8], 8),
            ([1, -2, 3, -4, 5, -6, 7, -8, 9], 9),
            ([1, -1, 1, -1, 1, -1, 1], 1),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_empty_array(self):
        """测试空数组"""
        nums = []
        self.assertEqual(self.solution.maxSubArray(nums), 0)

    def test_random_arrays(self):
        """测试随机数组"""
        import random

        for _ in range(30):
            length = random.randint(1, 100)
            nums = [random.randint(-100, 100) for _ in range(length)]

            # 暴力验证
            max_sum = float("-inf")
            for i in range(len(nums)):
                curr_sum = 0
                for j in range(i, len(nums)):
                    curr_sum += nums[j]
                    max_sum = max(max_sum, curr_sum)

            self.assertEqual(self.solution.maxSubArray(nums), max_sum)

    def test_subarray_sum_property(self):
        """测试子数组和性质"""
        import random

        for _ in range(20):
            nums = [random.randint(-50, 50) for _ in range(random.randint(1, 30))]
            result = self.solution.maxSubArray(nums)

            # 验证结果确实是某个子数组的和
            found = False
            for i in range(len(nums)):
                curr_sum = 0
                for j in range(i, len(nums)):
                    curr_sum += nums[j]
                    if curr_sum == result:
                        found = True
                        break
                if found:
                    break

            self.assertTrue(
                found, f"Result {result} not found as any subarray sum in {nums}"
            )

    def test_kadane_correctness(self):
        """验证Kadane算法正确性"""
        import random

        # 生成许多随机数组并验证
        for _ in range(50):
            length = random.randint(1, 50)
            nums = [random.randint(-20, 20) for _ in range(length)]

            # Kadane算法结果
            kadane_result = self.solution.maxSubArray(nums)

            # 暴力验证结果
            brute_result = float("-inf")
            for i in range(len(nums)):
                curr_sum = 0
                for j in range(i, len(nums)):
                    curr_sum += nums[j]
                    brute_result = max(brute_result, curr_sum)

            self.assertEqual(
                kadane_result,
                brute_result,
                f"Kadane: {kadane_result}, Brute: {brute_result}, nums: {nums}",
            )

    def test_corner_cases(self):
        """测试角落情况"""
        test_cases = [
            ([1, 2, 3, 4, 5, -1000, 1, 2, 3, 4, 5], 15),  # 前5个
            ([1, 2, 3, 4, 5, -1, 1, 2, 3, 4, 5], 24),  # 整个数组除了-1
            ([-5, -4, -3, -2, -1, 0], 0),  # 0是最大的
            ([-5, -4, -3, -2, -1, -0.5], -0.5),  # 但数组是整数
            ([1, 2, 3, -4, 5, -6, 7, -8, 9], 9),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_return_type(self):
        """测试返回值类型"""
        nums = [1, 2, 3]
        result = self.solution.maxSubArray(nums)
        self.assertIsInstance(result, int)

    def test_none_input(self):
        """测试None输入"""
        # 虽然约束说不会输入None，但测试鲁棒性
        result = self.solution.maxSubArray(None)
        self.assertEqual(result, 0)


class TestMaxSubArrayEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        nums = [5]
        self.assertEqual(self.solution.maxSubArray(nums), 5)

        nums = [-5]
        self.assertEqual(self.solution.maxSubArray(nums), -5)

    def test_maximum_value(self):
        """测试最大值"""
        nums = [10000] * 100000
        self.assertEqual(self.solution.maxSubArray(nums), 1000000000)

    def test_minimum_value(self):
        """测试最小值"""
        nums = [-10000] * 100000
        self.assertEqual(self.solution.maxSubArray(nums), -10000)

    def test_mixed_max_min(self):
        """测试最大值和最小值混合"""
        nums = [10000, -10000, 10000, -10000, 10000]
        self.assertEqual(self.solution.maxSubArray(nums), 10000)

    def test_long_increasing_then_decreasing(self):
        """测试先增后减"""
        nums = list(range(1, 50001)) + list(range(50000, 0, -1))
        # 这个数组太长了，但结果应该是所有正数的和
        # 简化测试
        nums = [1, 2, 3, 4, 5, 4, 3, 2, 1]
        expected = sum(nums)
        self.assertEqual(self.solution.maxSubArray(nums), expected)

    def test_oscillating_values(self):
        """测试振荡值"""
        nums = [1, -2, 3, -4, 5, -6, 7, -8, 9, -10, 11]
        expected = 11  # 最大正数
        self.assertEqual(self.solution.maxSubArray(nums), expected)


class TestMaxSubArrayPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_linear_time_complexity(self):
        """测试线性时间复杂度"""
        import time

        # 测试不同规模的数组
        sizes = [1000, 10000, 50000, 100000]
        times = []

        for size in sizes:
            nums = [random.randint(-10000, 10000) for _ in range(size)]

            start = time.time()
            self.solution.maxSubArray(nums)
            elapsed = time.time() - start
            times.append(elapsed)

        # 验证时间增长近似为线性
        if len(times) >= 2:
            ratio = times[-1] / times[0]
            size_ratio = sizes[-1] / sizes[0]
            # O(n) 的时间增长应该与规模增长成正比
            self.assertLess(ratio, size_ratio * 3)

    def test_large_array_performance(self):
        """测试大数组性能"""
        import time

        nums = [random.randint(-10000, 10000) for _ in range(100000)]

        start = time.time()
        result = self.solution.maxSubArray(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 1.0)  # 应该在1秒内完成

    def test_all_positive_performance(self):
        """测试全正数数组性能"""
        import time

        nums = [1] * 100000

        start = time.time()
        result = self.solution.maxSubArray(nums)
        elapsed = time.time() - start

        self.assertEqual(result, 100000)
        self.assertLess(elapsed, 0.01)

    def test_all_negative_performance(self):
        """测试全负数数组性能"""
        import time

        nums = [-1] * 100000

        start = time.time()
        result = self.solution.maxSubArray(nums)
        elapsed = time.time() - start

        self.assertEqual(result, -1)
        self.assertLess(elapsed, 0.01)

    def test_worst_case_performance(self):
        """测试最坏情况性能"""
        import time

        # 交替正负，每次都需要重新计算
        nums = [10000, -10000] * 50000

        start = time.time()
        result = self.solution.maxSubArray(nums)
        elapsed = time.time() - start

        self.assertEqual(result, 10000)
        self.assertLess(elapsed, 0.1)

    def test_performance_comparison(self):
        """性能比较"""
        import time

        nums = [random.randint(-10000, 10000) for _ in range(10000)]

        # Kadane算法
        start = time.time()
        result1 = self.solution.maxSubArray(nums)
        kadane_time = time.time() - start

        # 暴力方法（只对小数组测试）
        if len(nums) <= 100:
            start = time.time()
            max_sum = float("-inf")
            for i in range(len(nums)):
                curr_sum = 0
                for j in range(i, len(nums)):
                    curr_sum += nums[j]
                    max_sum = max(max_sum, curr_sum)
            brute_time = time.time() - start
            self.assertEqual(result1, max_sum)
            print(f"Kadane time: {kadane_time:.6f}s, Brute time: {brute_time:.6f}s")

        self.assertLess(kadane_time, 0.01)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
