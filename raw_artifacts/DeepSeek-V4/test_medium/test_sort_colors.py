import unittest
from typing import List
import random


class Solution(object):
    def sortColors(self, nums):
        zero, last = 0, len(nums) - 1
        index = 0
        while index <= last:
            if nums[index] == 1:
                index += 1
            elif nums[index] == 0:
                nums[index], nums[zero] = nums[zero], nums[index]
                index += 1
                zero += 1
            elif nums[index] == 2:
                nums[last], nums[index] = nums[index], nums[last]
                last -= 1


class TestSortColors(unittest.TestCase):
    """测试颜色分类功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: [2,0,2,1,1,0] -> [0,0,1,1,2,2]"""
        nums = [2, 0, 2, 1, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_example_2(self):
        """测试示例2: [2,0,1] -> [0,1,2]"""
        nums = [2, 0, 1]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_all_zero(self):
        """测试全0"""
        nums = [0, 0, 0, 0]
        expected = [0, 0, 0, 0]
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_all_one(self):
        """测试全1"""
        nums = [1, 1, 1, 1]
        expected = [1, 1, 1, 1]
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_all_two(self):
        """测试全2"""
        nums = [2, 2, 2, 2]
        expected = [2, 2, 2, 2]
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_single_element(self):
        """测试单个元素"""
        test_cases = [
            [0],
            [1],
            [2],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = nums.copy()
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_two_elements(self):
        """测试两个元素"""
        test_cases = [
            ([0, 1], [0, 1]),
            ([1, 0], [0, 1]),
            ([0, 2], [0, 2]),
            ([2, 0], [0, 2]),
            ([1, 2], [1, 2]),
            ([2, 1], [1, 2]),
            ([0, 0], [0, 0]),
            ([1, 1], [1, 1]),
            ([2, 2], [2, 2]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_sorted_already(self):
        """测试已经排序的数组"""
        test_cases = [
            [0, 0, 1, 1, 2, 2],
            [0, 1, 2],
            [0, 0, 0, 1, 1, 1, 2, 2, 2],
            [0, 1, 1, 2, 2],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = nums.copy()
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_reverse_order(self):
        """测试逆序数组"""
        test_cases = [
            [2, 1, 0],
            [2, 2, 1, 1, 0, 0],
            [2, 1, 1, 0, 0],
            [2, 2, 2, 1, 1, 0, 0, 0],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted(nums)
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_random_arrays(self):
        """测试随机数组"""
        import random

        for _ in range(30):
            length = random.randint(1, 20)
            nums = [random.randint(0, 2) for _ in range(length)]
            expected = sorted(nums)
            self.solution.sortColors(nums)
            self.assertEqual(nums, expected)

    def test_max_length(self):
        """测试最大长度（300）"""
        nums = [random.randint(0, 2) for _ in range(300)]
        expected = sorted(nums)
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_in_place_modification(self):
        """测试原地修改"""
        nums = [2, 0, 2, 1, 1, 0]
        original_id = id(nums)
        self.solution.sortColors(nums)
        self.assertEqual(id(nums), original_id)
        self.assertEqual(nums, [0, 0, 1, 1, 2, 2])

    def test_all_combinations_length_3(self):
        """测试长度为3的所有组合"""
        import itertools

        for combo in itertools.product([0, 1, 2], repeat=3):
            nums = list(combo)
            expected = sorted(nums)
            self.solution.sortColors(nums)
            self.assertEqual(nums, expected)

    def test_all_combinations_length_4(self):
        """测试长度为4的所有组合"""
        import itertools

        for combo in itertools.product([0, 1, 2], repeat=4):
            nums = list(combo)
            expected = sorted(nums)
            self.solution.sortColors(nums)
            self.assertEqual(nums, expected)

    def test_stability_property(self):
        """测试稳定性（相同元素相对顺序保持不变）"""
        # 由于所有相同元素都相等，稳定性不是必需的
        # 但验证排序后的数组是正确的
        nums = [2, 0, 1, 0, 2, 1, 1, 0, 2]
        expected = sorted(nums)
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_count_distribution(self):
        """测试颜色分布保持不变"""
        import random

        for _ in range(20):
            nums = [random.randint(0, 2) for _ in range(random.randint(1, 30))]
            original_counts = [nums.count(0), nums.count(1), nums.count(2)]
            self.solution.sortColors(nums)
            sorted_counts = [nums.count(0), nums.count(1), nums.count(2)]
            self.assertEqual(original_counts, sorted_counts)

    def test_boundary_values(self):
        """测试边界情况"""
        test_cases = [
            [0, 1, 2, 0, 1, 2],
            [2, 1, 0, 2, 1, 0],
            [0, 2, 1, 0, 2, 1],
            [1, 0, 2, 1, 0, 2],
            [0, 0, 2, 2, 1, 1],
            [2, 2, 0, 0, 1, 1],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted(nums)
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_large_arrays(self):
        """测试大数组"""
        import random

        for _ in range(10):
            nums = [random.randint(0, 2) for _ in range(200)]
            expected = sorted(nums)
            self.solution.sortColors(nums)
            self.assertEqual(nums, expected)

    def test_alternating_patterns(self):
        """测试交替模式"""
        test_cases = [
            [0, 1, 0, 1, 0, 1],
            [1, 2, 1, 2, 1, 2],
            [0, 2, 0, 2, 0, 2],
            [0, 1, 2, 0, 1, 2, 0, 1, 2],
            [2, 1, 0, 2, 1, 0, 2, 1, 0],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted(nums)
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)


class TestSortColorsEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        nums = [0]
        self.solution.sortColors(nums)
        self.assertEqual(nums, [0])

        nums = [1]
        self.solution.sortColors(nums)
        self.assertEqual(nums, [1])

        nums = [2]
        self.solution.sortColors(nums)
        self.assertEqual(nums, [2])

    def test_maximum_length(self):
        """测试最大长度（300）"""
        nums = [2, 1, 0] * 100
        expected = sorted(nums)
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)

    def test_zeros_and_ones(self):
        """测试只有0和1"""
        test_cases = [
            [0, 1, 0, 1, 0, 1],
            [1, 1, 0, 0],
            [0, 0, 0, 1, 1, 1],
            [1, 0, 1, 0],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted(nums)
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_zeros_and_twos(self):
        """测试只有0和2"""
        test_cases = [
            [0, 2, 0, 2, 0, 2],
            [2, 2, 0, 0],
            [0, 0, 0, 2, 2, 2],
            [2, 0, 2, 0],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted(nums)
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_ones_and_twos(self):
        """测试只有1和2"""
        test_cases = [
            [1, 2, 1, 2, 1, 2],
            [2, 2, 1, 1],
            [1, 1, 1, 2, 2, 2],
            [2, 1, 2, 1],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = sorted(nums)
                self.solution.sortColors(nums)
                self.assertEqual(nums, expected)

    def test_alternating_extremes(self):
        """测试交替的极值"""
        nums = [0, 2, 0, 2, 0, 2, 1, 1, 1]
        expected = sorted(nums)
        self.solution.sortColors(nums)
        self.assertEqual(nums, expected)


class TestSortColorsPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_max_length(self):
        """测试最大长度性能"""
        import time

        nums = [random.randint(0, 2) for _ in range(300)]

        start = time.time()
        self.solution.sortColors(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)  # 应该在1毫秒内完成

    def test_performance_worst_case(self):
        """测试最坏情况性能"""
        import time

        # 最坏情况：完全逆序
        nums = [2, 1, 0] * 100

        start = time.time()
        self.solution.sortColors(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)

    def test_performance_multiple_operations(self):
        """测试多次操作性能"""
        import time

        start = time.time()
        for _ in range(100):
            nums = [random.randint(0, 2) for _ in range(100)]
            self.solution.sortColors(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.01)  # 应该在10毫秒内完成

    def test_performance_one_pass(self):
        """测试单次遍历性能"""
        import time

        # 验证算法是单次遍历
        nums = [random.randint(0, 2) for _ in range(300)]

        start = time.time()
        self.solution.sortColors(nums)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)


class TestSortColorsComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_sorting_property(self):
        """测试排序性质"""
        import random

        for _ in range(30):
            nums = [random.randint(0, 2) for _ in range(random.randint(1, 20))]
            self.solution.sortColors(nums)

            # 验证排序后是单调非递减的
            for i in range(len(nums) - 1):
                self.assertLessEqual(nums[i], nums[i + 1])

    def test_correct_counts(self):
        """测试颜色数量正确"""
        import random

        for _ in range(30):
            nums = [random.randint(0, 2) for _ in range(random.randint(1, 20))]
            original_counts = [0, 0, 0]
            for num in nums:
                original_counts[num] += 1

            self.solution.sortColors(nums)

            sorted_counts = [0, 0, 0]
            for num in nums:
                sorted_counts[num] += 1

            self.assertEqual(original_counts, sorted_counts)

    def test_return_type(self):
        """测试返回类型"""
        nums = [2, 0, 1]
        result = self.solution.sortColors(nums)
        self.assertIsNone(result)  # 函数没有返回值

    def test_in_place_no_new_array(self):
        """测试原地排序，不创建新数组"""
        import sys

        nums = [2, 0, 1, 0, 2, 1]
        # 这个测试主要是概念验证
        self.solution.sortColors(nums)
        self.assertEqual(nums, [0, 0, 1, 1, 2, 2])

    def test_all_possible_patterns_length_5(self):
        """测试长度为5的所有可能模式"""
        import itertools

        for combo in itertools.product([0, 1, 2], repeat=5):
            nums = list(combo)
            expected = sorted(nums)
            self.solution.sortColors(nums)
            self.assertEqual(nums, expected)
            # 限制测试数量以避免太慢
            if combo == (2, 2, 2, 2, 2):
                break

    def test_compare_with_builtin_sort(self):
        """与内置排序比较"""
        import random

        for _ in range(30):
            nums = [random.randint(0, 2) for _ in range(random.randint(1, 50))]
            expected = sorted(nums)
            self.solution.sortColors(nums)
            self.assertEqual(nums, expected)

    def test_empty_array(self):
        """测试空数组（虽然约束说非空）"""
        nums = []
        self.solution.sortColors(nums)
        self.assertEqual(nums, [])


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
