import unittest
from typing import List
import itertools


class Solution(object):
    def subsets(self, nums):
        result = [[]]
        for num in nums:
            for j in range(len(result)):
                result.append(result[j] + [num])
        return result


class TestSubsets(unittest.TestCase):
    """测试生成所有子集功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: nums=[1,2,3]"""
        nums = [1, 2, 3]
        expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        result = self.solution.subsets(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example_2(self):
        """测试示例2: nums=[0]"""
        nums = [0]
        expected = [[], [0]]
        result = self.solution.subsets(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_single_element(self):
        """测试单个元素"""
        test_cases = [
            ([1], [[], [1]]),
            ([5], [[], [5]]),
            ([-10], [[], [-10]]),
            ([0], [[], [0]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.subsets(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_two_elements(self):
        """测试两个元素"""
        test_cases = [
            ([1, 2], [[], [1], [2], [1, 2]]),
            ([0, 1], [[], [0], [1], [0, 1]]),
            ([-1, 1], [[], [-1], [1], [-1, 1]]),
            ([5, 10], [[], [5], [10], [5, 10]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.subsets(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_three_elements(self):
        """测试三个元素"""
        test_cases = [
            ([1, 2, 3], [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]),
            ([0, 1, 2], [[], [0], [1], [2], [0, 1], [0, 2], [1, 2], [0, 1, 2]]),
            ([-1, 0, 1], [[], [-1], [0], [1], [-1, 0], [-1, 1], [0, 1], [-1, 0, 1]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.subsets(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_four_elements(self):
        """测试四个元素"""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        expected_count = 16  # 2^4
        self.assertEqual(len(result), expected_count)

        # 验证所有子集都是唯一的
        unique_subsets = set(tuple(sorted(subset)) for subset in result)
        self.assertEqual(len(unique_subsets), expected_count)

        # 验证每个子集都包含正确的元素
        for subset in result:
            self.assertTrue(all(num in nums for num in subset))

    def test_five_elements(self):
        """测试五个元素"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)
        expected_count = 32  # 2^5
        self.assertEqual(len(result), expected_count)

        # 验证所有子集都是唯一的
        unique_subsets = set(tuple(sorted(subset)) for subset in result)
        self.assertEqual(len(unique_subsets), expected_count)

    def test_six_elements(self):
        """测试六个元素"""
        nums = [1, 2, 3, 4, 5, 6]
        result = self.solution.subsets(nums)
        expected_count = 64  # 2^6
        self.assertEqual(len(result), expected_count)

        # 验证所有子集都是唯一的
        unique_subsets = set(tuple(sorted(subset)) for subset in result)
        self.assertEqual(len(unique_subsets), expected_count)

    def test_seven_elements(self):
        """测试七个元素"""
        nums = [1, 2, 3, 4, 5, 6, 7]
        result = self.solution.subsets(nums)
        expected_count = 128  # 2^7
        self.assertEqual(len(result), expected_count)

    def test_eight_elements(self):
        """测试八个元素"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8]
        result = self.solution.subsets(nums)
        expected_count = 256  # 2^8
        self.assertEqual(len(result), expected_count)

    def test_nine_elements(self):
        """测试九个元素"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        result = self.solution.subsets(nums)
        expected_count = 512  # 2^9
        self.assertEqual(len(result), expected_count)

    def test_ten_elements(self):
        """测试十个元素（最大长度）"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = self.solution.subsets(nums)
        expected_count = 1024  # 2^10
        self.assertEqual(len(result), expected_count)

        # 验证所有子集都是唯一的
        unique_subsets = set(tuple(sorted(subset)) for subset in result)
        self.assertEqual(len(unique_subsets), expected_count)

    def test_negative_numbers(self):
        """测试负数"""
        nums = [-1, -2, -3]
        expected = [[], [-1], [-2], [-3], [-1, -2], [-1, -3], [-2, -3], [-1, -2, -3]]
        result = self.solution.subsets(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_boundary_values(self):
        """测试边界值（-10 和 10）"""
        nums = [-10, 0, 10]
        expected = [[], [-10], [0], [10], [-10, 0], [-10, 10], [0, 10], [-10, 0, 10]]
        result = self.solution.subsets(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_mixed_values(self):
        """测试混合值"""
        nums = [-5, 0, 5, 10]
        result = self.solution.subsets(nums)
        expected_count = 16
        self.assertEqual(len(result), expected_count)

        # 验证所有子集包含正确的元素
        for subset in result:
            self.assertTrue(all(num in nums for num in subset))

    def test_compare_with_itertools(self):
        """与itertools.combinations比较"""
        import itertools

        test_cases = [
            [1, 2, 3],
            [0, 1, 2, 3],
            [1, -1, 2],
            [5, 10, 15, 20],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                # 使用itertools生成所有子集
                expected = []
                for r in range(len(nums) + 1):
                    for combo in itertools.combinations(nums, r):
                        expected.append(list(combo))

                result = self.solution.subsets(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_empty_array(self):
        """测试空数组（虽然约束说至少1个元素）"""
        nums = []
        expected = [[]]
        result = self.solution.subsets(nums)
        self.assertEqual(result, expected)

    def test_no_duplicate_subsets(self):
        """测试没有重复子集"""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)

        # 转换为元组集合去重
        unique = set(tuple(sorted(subset)) for subset in result)
        self.assertEqual(len(unique), len(result))

    def test_power_set_size(self):
        """测试幂集大小（2^n）"""
        for n in range(1, 11):
            nums = list(range(1, n + 1))
            result = self.solution.subsets(nums)
            self.assertEqual(len(result), 2**n)

    def test_subset_elements(self):
        """测试子集元素正确性"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)

        for subset in result:
            # 验证子集中的元素都在原数组中
            for num in subset:
                self.assertIn(num, nums)

            # 验证子集没有重复元素
            self.assertEqual(len(subset), len(set(subset)))

    def test_order_independence(self):
        """测试返回顺序可以任意"""
        nums = [1, 2, 3]
        result1 = self.solution.subsets(nums)
        result2 = self.solution.subsets(nums)

        # 两次调用应该返回相同的结果（顺序可能不同）
        self.assertEqual(sorted(result1), sorted(result2))

    def test_random_arrays(self):
        """测试随机数组"""
        import random

        for _ in range(20):
            length = random.randint(1, 8)
            nums = random.sample(range(-10, 11), length)

            result = self.solution.subsets(nums)
            expected_count = 2**length
            self.assertEqual(len(result), expected_count)

            # 验证所有子集都是唯一的
            unique = set(tuple(sorted(subset)) for subset in result)
            self.assertEqual(len(unique), expected_count)

    def test_all_possible_subsets(self):
        """测试所有可能的子集都存在"""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)

        # 检查是否包含空集
        self.assertIn([], result)

        # 检查是否包含单元素子集
        for num in nums:
            self.assertIn([num], result)

        # 检查是否包含完整集合
        self.assertIn(sorted(nums), sorted(result))

    def test_return_type(self):
        """测试返回类型"""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)

        self.assertIsInstance(result, list)
        for subset in result:
            self.assertIsInstance(subset, list)
            for num in subset:
                self.assertIsInstance(num, int)


class TestSubsetsEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        nums = [1]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 2)
        self.assertIn([], result)
        self.assertIn([1], result)

    def test_maximum_length(self):
        """测试最大长度（10）"""
        nums = list(range(10))
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 1024)

        # 验证所有子集的长度正确
        for subset in result:
            self.assertTrue(0 <= len(subset) <= 10)

    def test_all_same_abs_values(self):
        """测试绝对值相同但符号不同的情况"""
        nums = [-1, 0, 1]
        result = self.solution.subsets(nums)
        expected = [[], [-1], [0], [1], [-1, 0], [-1, 1], [0, 1], [-1, 0, 1]]
        self.assertEqual(sorted(result), sorted(expected))

    def test_negative_and_positive(self):
        """测试正负数混合"""
        nums = [-2, -1, 1, 2]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 16)

        # 验证所有子集都是唯一的
        unique = set(tuple(sorted(subset)) for subset in result)
        self.assertEqual(len(unique), 16)

    def test_consecutive_numbers(self):
        """测试连续数字"""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        expected_count = 16
        self.assertEqual(len(result), expected_count)

        # 验证包含所有可能的长度
        lengths = [len(subset) for subset in result]
        for i in range(5):
            self.assertIn(i, lengths)


class TestSubsetsPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_10_elements(self):
        """测试10个元素的性能"""
        import time

        nums = list(range(10))

        start = time.time()
        result = self.solution.subsets(nums)
        elapsed = time.time() - start

        self.assertEqual(len(result), 1024)
        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成

    def test_performance_8_elements(self):
        """测试8个元素的性能"""
        import time

        nums = list(range(8))

        start = time.time()
        result = self.solution.subsets(nums)
        elapsed = time.time() - start

        self.assertEqual(len(result), 256)
        self.assertLess(elapsed, 0.001)

    def test_performance_multiple_calls(self):
        """测试多次调用性能"""
        import time

        nums = list(range(8))

        start = time.time()
        for _ in range(100):
            self.solution.subsets(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.1)  # 应该在100毫秒内完成


class TestSubsetsComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_elements_unique(self):
        """测试所有元素都是唯一的（约束保证）"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)

        # 检查是否有重复子集
        subsets_as_tuples = [tuple(sorted(subset)) for subset in result]
        self.assertEqual(len(subsets_as_tuples), len(set(subsets_as_tuples)))

    def test_subset_size_property(self):
        """测试子集大小性质"""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)

        # 统计不同大小的子集数量
        size_counts = {}
        for subset in result:
            size = len(subset)
            size_counts[size] = size_counts.get(size, 0) + 1

        # 对于n个元素，大小为k的子集有C(n,k)个
        expected_counts = {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}
        self.assertEqual(size_counts, expected_counts)

    def test_inclusion_property(self):
        """测试包含性质"""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)

        # 对于每个子集，验证其元素都在原数组中
        for subset in result:
            for num in subset:
                self.assertIn(num, nums)

    def test_not_modify_input(self):
        """测试不修改输入数组"""
        nums = [1, 2, 3]
        original = nums.copy()
        self.solution.subsets(nums)
        self.assertEqual(nums, original)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
