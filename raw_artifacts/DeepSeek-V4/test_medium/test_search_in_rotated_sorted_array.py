import unittest
from typing import List


class Solution(object):
    def search(self, nums, target):
        if not nums:
            return -1

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if target >= nums[left] and target <= nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if target >= nums[mid] and target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


class TestSearchInRotatedSortedArray(unittest.TestCase):
    """测试在旋转排序数组中搜索目标值功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: nums=[4,5,6,7,0,1,2], target=0 -> 4"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        target = 0
        self.assertEqual(self.solution.search(nums, target), 4)

    def test_example_2(self):
        """测试示例2: nums=[4,5,6,7,0,1,2], target=3 -> -1"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        target = 3
        self.assertEqual(self.solution.search(nums, target), -1)

    def test_example_3(self):
        """测试示例3: nums=[1], target=0 -> -1"""
        nums = [1]
        target = 0
        self.assertEqual(self.solution.search(nums, target), -1)

    def test_single_element_found(self):
        """测试单个元素且找到"""
        nums = [5]
        target = 5
        self.assertEqual(self.solution.search(nums, target), 0)

    def test_single_element_not_found(self):
        """测试单个元素且未找到"""
        nums = [5]
        target = 3
        self.assertEqual(self.solution.search(nums, target), -1)

    def test_no_rotation(self):
        """测试未旋转的数组"""
        nums = [1, 2, 3, 4, 5, 6, 7]
        test_cases = [
            (1, 0),
            (3, 2),
            (5, 4),
            (7, 6),
            (0, -1),
            (8, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_rotation_by_1(self):
        """测试左旋转1位"""
        nums = [7, 1, 2, 3, 4, 5, 6]
        test_cases = [
            (7, 0),
            (1, 1),
            (3, 3),
            (6, 6),
            (0, -1),
            (8, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_rotation_by_2(self):
        """测试左旋转2位"""
        nums = [6, 7, 1, 2, 3, 4, 5]
        test_cases = [
            (6, 0),
            (7, 1),
            (1, 2),
            (3, 4),
            (5, 6),
            (0, -1),
            (8, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_rotation_by_3(self):
        """测试左旋转3位"""
        nums = [5, 6, 7, 1, 2, 3, 4]
        test_cases = [
            (5, 0),
            (6, 1),
            (7, 2),
            (1, 3),
            (2, 4),
            (4, 6),
            (0, -1),
            (8, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_rotation_with_negative_numbers(self):
        """测试包含负数的旋转数组"""
        nums = [3, 4, 5, -2, -1, 0, 1, 2]
        test_cases = [
            (3, 0),
            (5, 2),
            (-2, 3),
            (0, 5),
            (2, 7),
            (6, -1),
            (-3, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_all_positive_rotation(self):
        """测试所有正数的旋转数组"""
        nums = [10, 20, 30, 40, 50, 1, 2, 3, 4, 5]
        test_cases = [
            (10, 0),
            (30, 2),
            (50, 4),
            (1, 5),
            (3, 7),
            (5, 9),
            (0, -1),
            (60, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_all_negative_rotation(self):
        """测试所有负数的旋转数组"""
        nums = [-1, -2, -3, -4, -5, -6, -7, -8]
        test_cases = [
            (-1, 0),
            (-3, 2),
            (-5, 4),
            (-8, 7),
            (0, -1),
            (-9, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_empty_array(self):
        """测试空数组"""
        nums = []
        target = 5
        self.assertEqual(self.solution.search(nums, target), -1)

    def test_boundary_values(self):
        """测试边界值"""
        nums = [-10000, -5000, 0, 5000, 10000]
        test_cases = [
            (-10000, 0),
            (0, 2),
            (10000, 4),
            (10001, -1),
            (-10001, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_rotation_with_max_values(self):
        """测试包含最大值的旋转数组"""
        nums = [10000, -10000, -5000, 0, 5000]
        test_cases = [
            (10000, 0),
            (-10000, 1),
            (0, 3),
            (5000, 4),
            (1000, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_length_2_rotation(self):
        """测试长度为2的旋转数组"""
        nums = [2, 1]
        test_cases = [
            (2, 0),
            (1, 1),
            (0, -1),
            (3, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_length_2_no_rotation(self):
        """测试长度为2的未旋转数组"""
        nums = [1, 2]
        test_cases = [
            (1, 0),
            (2, 1),
            (0, -1),
            (3, -1),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), expected)

    def test_random_rotations(self):
        """测试随机旋转"""
        import random

        for _ in range(30):
            # 生成有序数组
            length = random.randint(1, 20)
            nums = sorted([random.randint(-100, 100) for _ in range(length)])

            # 随机旋转
            k = random.randint(0, length - 1)
            rotated = nums[k:] + nums[:k]

            # 随机选择target（可能在数组中也可能不在）
            if random.random() < 0.6:
                # 在数组中
                target = random.choice(rotated)
                expected = rotated.index(target)
            else:
                # 可能不在数组中
                target = random.randint(-100, 100)
                expected = -1 if target not in rotated else rotated.index(target)

            with self.subTest(rotated=rotated, target=target):
                self.assertEqual(self.solution.search(rotated, target), expected)

    def test_logarithmic_complexity(self):
        """测试对数时间复杂度"""
        import time

        # 创建大数组
        nums = list(range(10000))
        # 旋转
        k = 5000
        nums = nums[k:] + nums[:k]

        start = time.time()
        self.solution.search(nums, 9999)
        elapsed = time.time() - start

        # 应该很快完成（O(log n)）
        self.assertLess(elapsed, 0.001)

    def test_all_positions(self):
        """测试数组中所有位置"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        for i, val in enumerate(nums):
            with self.subTest(value=val, expected_index=i):
                self.assertEqual(self.solution.search(nums, val), i)

    def test_target_not_in_array(self):
        """测试目标不在数组中"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        test_targets = [-1, 3, 8, 10]
        for target in test_targets:
            with self.subTest(target=target):
                self.assertEqual(self.solution.search(nums, target), -1)


class TestSearchInRotatedSortedArrayEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        nums = [1]
        self.assertEqual(self.solution.search(nums, 1), 0)
        self.assertEqual(self.solution.search(nums, 0), -1)

    def test_maximum_length(self):
        """测试最大长度（5000）"""
        nums = list(range(5000))
        # 旋转
        k = 2500
        nums = nums[k:] + nums[:k]

        # 测试查找存在的元素
        self.assertEqual(self.solution.search(nums, 2500), 0)
        self.assertEqual(self.solution.search(nums, 0), 2500)
        self.assertEqual(self.solution.search(nums, 4999), 2499)

        # 测试查找不存在的元素
        self.assertEqual(self.solution.search(nums, 5000), -1)
        self.assertEqual(self.solution.search(nums, -1), -1)

    def test_rotation_at_beginning(self):
        """测试在开头旋转（即未旋转）"""
        nums = [1, 2, 3, 4, 5]
        self.assertEqual(self.solution.search(nums, 1), 0)
        self.assertEqual(self.solution.search(nums, 5), 4)
        self.assertEqual(self.solution.search(nums, 0), -1)

    def test_rotation_at_end(self):
        """测试在末尾旋转（即旋转到开头）"""
        nums = [5, 1, 2, 3, 4]
        self.assertEqual(self.solution.search(nums, 5), 0)
        self.assertEqual(self.solution.search(nums, 1), 1)
        self.assertEqual(self.solution.search(nums, 4), 4)
        self.assertEqual(self.solution.search(nums, 0), -1)

    def test_all_same_elements(self):
        """测试所有元素相同（虽然约束说distinct）"""
        # 这个测试用于验证算法在非标准输入下的行为
        nums = [1, 1, 1, 1, 1]
        # 由于元素不唯一，算法可能返回任意匹配的索引
        result = self.solution.search(nums, 1)
        self.assertIn(result, range(5))
        self.assertEqual(self.solution.search(nums, 0), -1)

    def test_large_negative_values(self):
        """测试大的负值"""
        nums = [-5000, -4000, -3000, -2000, -1000]
        self.assertEqual(self.solution.search(nums, -5000), 0)
        self.assertEqual(self.solution.search(nums, -1000), 4)
        self.assertEqual(self.solution.search(nums, 0), -1)

    def test_positive_and_negative_mixed(self):
        """测试正负数混合"""
        nums = [-5, -3, -1, 0, 2, 4, 6]
        # 旋转
        nums = [2, 4, 6, -5, -3, -1, 0]
        self.assertEqual(self.solution.search(nums, 2), 0)
        self.assertEqual(self.solution.search(nums, -5), 3)
        self.assertEqual(self.solution.search(nums, 0), 6)
        self.assertEqual(self.solution.search(nums, 1), -1)


class TestSearchInRotatedSortedArrayPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_large_array(self):
        """测试大数组性能"""
        import time

        nums = list(range(5000))
        nums = nums[2500:] + nums[:2500]

        start = time.time()
        self.solution.search(nums, 2500)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)

    def test_performance_worst_case(self):
        """测试最坏情况性能"""
        import time

        nums = list(range(5000))
        nums = nums[2500:] + nums[:2500]

        # 查找不存在的元素（需要遍历所有可能的分支）
        start = time.time()
        self.solution.search(nums, 5000)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.001)

    def test_performance_multiple_searches(self):
        """测试多次搜索性能"""
        import time

        nums = list(range(5000))
        nums = nums[2500:] + nums[:2500]

        start = time.time()
        for i in range(100):
            self.solution.search(nums, i % 5000)
        elapsed = time.time() - start

        self.assertLess(elapsed, 0.01)


class TestSearchInRotatedSortedArrayComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_compare_with_linear_search(self):
        """与线性搜索比较"""
        import random

        for _ in range(30):
            # 生成随机数组
            length = random.randint(1, 30)
            nums = sorted([random.randint(-100, 100) for _ in range(length)])

            # 随机旋转
            k = random.randint(0, length - 1)
            rotated = nums[k:] + nums[:k]

            # 随机选择目标
            target = random.randint(-100, 100)

            # 线性搜索
            linear_result = -1
            for i, val in enumerate(rotated):
                if val == target:
                    linear_result = i
                    break

            # 二分搜索
            binary_result = self.solution.search(rotated, target)

            self.assertEqual(binary_result, linear_result)

    def test_return_type(self):
        """测试返回类型"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        result = self.solution.search(nums, 0)
        self.assertIsInstance(result, int)

    def test_search_all_values(self):
        """搜索所有值"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        for i in range(-1, 9):
            result = self.solution.search(nums, i)
            if i in nums:
                self.assertEqual(result, nums.index(i))
            else:
                self.assertEqual(result, -1)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
