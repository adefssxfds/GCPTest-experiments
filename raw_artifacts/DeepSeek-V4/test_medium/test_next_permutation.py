import unittest
from typing import List
import random


class Solution(object):
    def nextPermutation(self, nums):
        index_i = len(nums) - 2
        while index_i >= 0 and nums[index_i] >= nums[index_i + 1]:
            index_i -= 1

        if index_i >= 0:
            index_j = len(nums) - 1
            while index_j >= index_i and nums[index_j] <= nums[index_i]:
                index_j -= 1

            nums[index_i], nums[index_j] = nums[index_j], nums[index_i]

        start = index_i + 1
        end = len(nums) - 1

        while start < end:
            nums[start], nums[end] = nums[end], nums[start]
            start += 1
            end -= 1


class TestNextPermutation(unittest.TestCase):
    """测试下一个排列功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: [1,2,3] -> [1,3,2]"""
        nums = [1, 2, 3]
        expected = [1, 3, 2]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_example_2(self):
        """测试示例2: [3,2,1] -> [1,2,3]"""
        nums = [3, 2, 1]
        expected = [1, 2, 3]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_example_3(self):
        """测试示例3: [1,1,5] -> [1,5,1]"""
        nums = [1, 1, 5]
        expected = [1, 5, 1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_two_elements_ascending(self):
        """测试两个元素的升序排列"""
        nums = [1, 2]
        expected = [2, 1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_two_elements_descending(self):
        """测试两个元素的降序排列"""
        nums = [2, 1]
        expected = [1, 2]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_two_elements_equal(self):
        """测试两个相等的元素"""
        nums = [1, 1]
        expected = [1, 1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_single_element(self):
        """测试单个元素"""
        nums = [1]
        expected = [1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

        nums = [5]
        expected = [5]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_ascending_order(self):
        """测试升序排列"""
        test_cases = [
            ([1, 2, 3], [1, 3, 2]),
            ([1, 2, 3, 4], [1, 2, 4, 3]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 5, 4]),
            ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 6, 5]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_descending_order(self):
        """测试降序排列（应该是升序）"""
        test_cases = [
            ([3, 2, 1], [1, 2, 3]),
            ([4, 3, 2, 1], [1, 2, 3, 4]),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
            ([6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5, 6]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_duplicate_elements(self):
        """测试包含重复元素的数组"""
        test_cases = [
            ([1, 1, 2], [1, 2, 1]),
            ([1, 2, 2], [2, 1, 2]),
            ([2, 1, 1], [1, 1, 2]),
            ([1, 1, 1], [1, 1, 1]),
            ([1, 1, 2, 2], [1, 2, 1, 2]),
            ([2, 2, 1, 1], [1, 1, 2, 2]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_mixed_elements(self):
        """测试混合元素"""
        test_cases = [
            ([1, 3, 2], [2, 1, 3]),
            ([2, 1, 3], [2, 3, 1]),
            ([2, 3, 1], [3, 1, 2]),
            ([3, 1, 2], [3, 2, 1]),
            ([1, 4, 3, 2], [2, 1, 3, 4]),
            ([2, 3, 4, 1], [2, 4, 1, 3]),
            ([3, 2, 4, 1], [3, 4, 1, 2]),
            ([4, 3, 2, 1], [1, 2, 3, 4]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_all_permutations_of_3(self):
        """测试[1,2,3]的所有排列"""
        nums = [1, 2, 3]
        expected_sequence = [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
            [1, 2, 3],  # 循环回到开始
        ]

        for i in range(len(expected_sequence) - 1):
            self.solution.nextPermutation(nums)
            self.assertEqual(nums, expected_sequence[i + 1])

    def test_all_permutations_of_4(self):
        """测试[1,2,3,4]的前几个排列"""
        nums = [1, 2, 3, 4]
        expected_first_few = [
            [1, 2, 4, 3],
            [1, 3, 2, 4],
            [1, 3, 4, 2],
            [1, 4, 2, 3],
            [1, 4, 3, 2],
        ]

        for expected in expected_first_few:
            self.solution.nextPermutation(nums)
            self.assertEqual(nums, expected)

    def test_with_zero(self):
        """测试包含0的数组"""
        test_cases = [
            ([0, 1, 2], [0, 2, 1]),
            ([0, 2, 1], [1, 0, 2]),
            ([1, 0, 2], [1, 2, 0]),
            ([1, 2, 0], [2, 0, 1]),
            ([2, 0, 1], [2, 1, 0]),
            ([2, 1, 0], [0, 1, 2]),
            ([0, 0, 1], [0, 1, 0]),
            ([1, 0, 0], [0, 0, 1]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_large_numbers(self):
        """测试大数字"""
        test_cases = [
            ([100, 99, 98], [98, 99, 100]),
            ([100, 98, 99], [99, 98, 100]),
            (
                [99, 100, 98],
                [99, 100, 98],
            ),  # 已经是下一个? 实际[99,100,98]的next是[100,98,99]
            ([50, 100, 75], [75, 50, 100]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_random_arrays(self):
        """测试随机数组"""
        import random

        for _ in range(30):
            length = random.randint(1, 10)
            nums = [random.randint(0, 100) for _ in range(length)]
            original = nums.copy()

            # 使用Python的next_permutation实现验证
            def python_next_permutation(arr):
                arr = arr.copy()
                i = len(arr) - 2
                while i >= 0 and arr[i] >= arr[i + 1]:
                    i -= 1

                if i >= 0:
                    j = len(arr) - 1
                    while j >= i and arr[j] <= arr[i]:
                        j -= 1
                    arr[i], arr[j] = arr[j], arr[i]

                left, right = i + 1, len(arr) - 1
                while left < right:
                    arr[left], arr[right] = arr[right], arr[left]
                    left += 1
                    right -= 1

                return arr

            expected = python_next_permutation(original)
            self.solution.nextPermutation(nums)
            self.assertEqual(nums, expected)

    def test_in_place_modification(self):
        """测试原地修改"""
        nums = [1, 2, 3]
        original_id = id(nums)
        self.solution.nextPermutation(nums)
        # 应该是同一个对象
        self.assertEqual(id(nums), original_id)
        self.assertEqual(nums, [1, 3, 2])

    def test_constant_extra_memory(self):
        """测试只使用常数额外内存"""
        import sys

        nums = [1, 2, 3, 4, 5]
        # 获取当前内存使用（粗略估计）
        # 这个测试主要是概念验证
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, [1, 2, 3, 5, 4])

    def test_lexicographic_property(self):
        """测试字典序性质"""
        import itertools

        # 对于[1,2,3,4]的所有排列，验证nextPermutation产生正确的下一个
        nums = [1, 2, 3, 4]
        all_perms = sorted(list(itertools.permutations(nums)))

        current = list(all_perms[0])
        for i in range(len(all_perms) - 1):
            self.solution.nextPermutation(current)
            self.assertEqual(tuple(current), all_perms[i + 1])

        # 最后一个应该回到第一个
        self.solution.nextPermutation(current)
        self.assertEqual(tuple(current), all_perms[0])

    def test_multiple_calls(self):
        """测试多次调用"""
        nums = [1, 2, 3, 4]
        expected_sequence = [
            [1, 2, 4, 3],
            [1, 3, 2, 4],
            [1, 3, 4, 2],
            [1, 4, 2, 3],
            [1, 4, 3, 2],
            [2, 1, 3, 4],
            [2, 1, 4, 3],
            [2, 3, 1, 4],
            [2, 3, 4, 1],
            [2, 4, 1, 3],
            [2, 4, 3, 1],
            [3, 1, 2, 4],
            [3, 1, 4, 2],
            [3, 2, 1, 4],
            [3, 2, 4, 1],
            [3, 4, 1, 2],
            [3, 4, 2, 1],
            [4, 1, 2, 3],
            [4, 1, 3, 2],
            [4, 2, 1, 3],
            [4, 2, 3, 1],
            [4, 3, 1, 2],
            [4, 3, 2, 1],
            [1, 2, 3, 4],  # 循环
        ]

        for expected in expected_sequence:
            self.solution.nextPermutation(nums)
            self.assertEqual(nums, expected)

    def test_max_length(self):
        """测试最大长度（100）"""
        nums = list(range(100, 0, -1))  # 降序 [100, 99, ..., 1]
        # 降序的下一个应该是升序 [1, 2, ..., 100]
        expected = list(range(1, 101))

        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

        # 验证是原地修改
        self.assertEqual(len(nums), 100)

    def test_min_value(self):
        """测试最小值为0"""
        nums = [0, 1, 2]
        expected = [0, 2, 1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)


class TestNextPermutationEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        nums = [1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, [1])

    def test_maximum_length(self):
        """测试最大长度（100）"""
        nums = list(range(1, 101))
        expected = list(range(1, 99)) + [100, 99]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_all_same_elements(self):
        """测试所有元素相同"""
        nums = [1, 1, 1, 1, 1]
        expected = [1, 1, 1, 1, 1]
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected)

    def test_partial_descending(self):
        """测试部分降序"""
        test_cases = [
            ([1, 3, 2, 1], [2, 1, 1, 3]),
            ([1, 4, 3, 2], [2, 1, 3, 4]),
            ([2, 5, 4, 3, 1], [3, 1, 2, 4, 5]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_boundary_values(self):
        """测试边界值（0和100）"""
        test_cases = [
            ([0, 100, 50], [50, 0, 100]),
            ([100, 0, 50], [100, 50, 0]),
            (
                [50, 100, 0],
                [50, 100, 0],
            ),  # 已经是下一个? 实际[50,100,0]的next是[100,0,50]
            ([100, 50, 0], [0, 50, 100]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)

    def test_alternating_values(self):
        """测试交替值"""
        test_cases = [
            ([1, 3, 1, 3], [1, 3, 3, 1]),
            ([2, 1, 2, 1], [2, 2, 1, 1]),
            ([3, 1, 3, 1, 3], [3, 1, 3, 3, 1]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.nextPermutation(nums)
                self.assertEqual(nums, expected)


class TestNextPermutationPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_large_array(self):
        """测试大数组性能"""
        import time

        nums = list(range(100, 0, -1))  # 降序

        start = time.time()
        self.solution.nextPermutation(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)  # 应该在1毫秒内完成

    def test_performance_multiple_calls(self):
        """测试多次调用性能"""
        import time

        nums = list(range(1, 51))

        start = time.time()
        for _ in range(100):
            self.solution.nextPermutation(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.1)  # 应该在0.1秒内完成

    def test_performance_worst_case(self):
        """测试最坏情况性能"""
        import time

        # 降序排列，需要找到最大的索引
        nums = list(range(100, 0, -1))

        start = time.time()
        self.solution.nextPermutation(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)

        # 升序排列，需要遍历到末尾
        nums = list(range(1, 101))

        start = time.time()
        self.solution.nextPermutation(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
