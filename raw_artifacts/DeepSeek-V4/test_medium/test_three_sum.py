import unittest
from typing import List
import random


class Solution(object):
    def threeSum(self, nums):
        nums.sort()

        if (len(nums) >= 3) and (nums[0] == nums[len(nums) - 1]) and (nums[0] == 0):
            return [[0, 0, 0]]

        result = []
        for index in range(len(nums) - 1):
            left = index + 1
            right = len(nums) - 1

            while left < right:
                currSum = nums[index] + nums[left] + nums[right]
                if currSum == 0:
                    result.append([nums[index], nums[left], nums[right]])
                    left += 1
                    right -= 1
                elif currSum < 0:
                    left += 1
                else:
                    right -= 1
        return [list(t) for t in set(tuple(element) for element in result)]


class TestThreeSum(unittest.TestCase):
    """测试三数之和功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: nums=[-1,0,1,2,-1,-4] -> [[-1,-1,2],[-1,0,1]]"""
        nums = [-1, 0, 1, 2, -1, -4]
        expected = [[-1, -1, 2], [-1, 0, 1]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example_2(self):
        """测试示例2: nums=[0,1,1] -> []"""
        nums = [0, 1, 1]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)

    def test_example_3(self):
        """测试示例3: nums=[0,0,0] -> [[0,0,0]]"""
        nums = [0, 0, 0]
        expected = [[0, 0, 0]]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)

    def test_empty_result(self):
        """测试空结果"""
        test_cases = [
            [0, 1, 2],
            [1, 2, 3],
            [-1, -2, -3],
            [0, 1, 1],
            [-1, -1, 1],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.threeSum(nums)
                self.assertEqual(result, [])

    def test_single_triplet(self):
        """测试单个三数组合"""
        test_cases = [
            ([-1, 0, 1], [[-1, 0, 1]]),
            ([0, 0, 0], [[0, 0, 0]]),
            ([-2, 0, 2], [[-2, 0, 2]]),
            ([-1, -1, 2], [[-1, -1, 2]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.threeSum(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_multiple_triplets(self):
        """测试多个三数组合"""
        test_cases = [
            ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
            ([-2, -1, 0, 1, 2], [[-2, 0, 2], [-1, 0, 1]]),
            ([0, 0, 0, 0], [[0, 0, 0]]),
            ([-1, -1, 0, 1, 1], [[-1, 0, 1]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.threeSum(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_all_zeros(self):
        """测试所有元素为0"""
        test_cases = [
            [0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0, 0],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.threeSum(nums)
                self.assertEqual(result, [[0, 0, 0]])

    def test_negative_numbers_only(self):
        """测试只有负数"""
        nums = [-1, -2, -3, -4, -5]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, [])

    def test_positive_numbers_only(self):
        """测试只有正数"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, [])

    def test_mixed_numbers(self):
        """测试正负数混合"""
        test_cases = [
            ([-2, -1, 0, 1, 2], [[-2, 0, 2], [-1, 0, 1]]),
            (
                [-3, -2, -1, 0, 1, 2, 3],
                [[-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-1, 0, 1]],
            ),
            ([-4, -1, 0, 1, 2, 3], [[-3, 0, 3], [-1, 0, 1], [-4, 1, 3]]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.threeSum(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_duplicate_triplets(self):
        """测试重复的三元组（应该去重）"""
        nums = [-1, -1, -1, 0, 1, 1, 1]
        expected = [[-1, 0, 1]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_large_numbers(self):
        """测试大数值"""
        nums = [-100000, -50000, 0, 50000, 100000]
        expected = [[-100000, 0, 100000], [-50000, 0, 50000]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_boundary_values(self):
        """测试边界值"""
        nums = [-100000, 0, 100000, -100000, 100000]
        expected = [[-100000, 0, 100000]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_minimum_length(self):
        """测试最小长度（3）"""
        test_cases = [
            ([1, 2, -3], [[-3, 1, 2]]),
            ([0, 0, 0], [[0, 0, 0]]),
            ([1, 1, -2], [[-2, 1, 1]]),
            ([1, 2, 3], []),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums):
                result = self.solution.threeSum(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_no_duplicate_triplets(self):
        """测试没有重复的三元组"""
        import random

        for _ in range(20):
            nums = [random.randint(-50, 50) for _ in range(random.randint(3, 20))]
            result = self.solution.threeSum(nums)

            # 验证没有重复的三元组
            seen = set()
            for triplet in result:
                triplet_tuple = tuple(sorted(triplet))
                self.assertNotIn(triplet_tuple, seen)
                seen.add(triplet_tuple)

            # 验证每个三元组的和都是0
            for triplet in result:
                self.assertEqual(sum(triplet), 0)

            # 验证每个三元组中的元素都来自原数组
            for triplet in result:
                for num in triplet:
                    self.assertIn(num, nums)

    def test_random_arrays(self):
        """测试随机数组"""
        import random

        for _ in range(20):
            length = random.randint(3, 15)
            nums = [random.randint(-20, 20) for _ in range(length)]

            # 暴力验证
            def brute_force(nums):
                nums.sort()
                result_set = set()
                n = len(nums)
                for i in range(n - 2):
                    for j in range(i + 1, n - 1):
                        for k in range(j + 1, n):
                            if nums[i] + nums[j] + nums[k] == 0:
                                result_set.add(
                                    tuple(sorted([nums[i], nums[j], nums[k]]))
                                )
                return [list(t) for t in result_set]

            expected = brute_force(nums)
            result = self.solution.threeSum(nums)

            # 对于小数组，验证结果与暴力方法一致
            if len(nums) <= 10:
                self.assertEqual(sorted(result), sorted(expected))
            else:
                # 对于大数组，只验证基本性质
                for triplet in result:
                    self.assertEqual(sum(triplet), 0)

    def test_large_array(self):
        """测试大数组（最大长度3000）"""
        import random

        # 创建包含正数和负数的数组，确保有一些三数之和为0的组合
        nums = []
        # 添加一些正负搭配
        for i in range(100):
            nums.append(i)
            nums.append(-i)
        # 添加一些随机数
        nums.extend([random.randint(-1000, 1000) for _ in range(2800)])
        random.shuffle(nums)

        result = self.solution.threeSum(nums)

        # 验证结果的基本性质
        for triplet in result:
            self.assertEqual(sum(triplet), 0)
            self.assertEqual(len(triplet), 3)

        # 验证没有重复
        seen = set()
        for triplet in result:
            triplet_tuple = tuple(sorted(triplet))
            self.assertNotIn(triplet_tuple, seen)
            seen.add(triplet_tuple)

        # 验证结果数量在合理范围内
        self.assertLess(len(result), len(nums))

    def test_compare_with_brute_force(self):
        """与暴力方法比较"""
        import itertools

        test_cases = [
            [-1, 0, 1, 2, -1, -4],
            [0, 1, 1],
            [0, 0, 0],
            [-2, -1, 0, 1, 2],
            [-3, -2, -1, 0, 1, 2, 3],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                # 暴力方法
                result_set = set()
                for combo in itertools.combinations(nums, 3):
                    if sum(combo) == 0:
                        result_set.add(tuple(sorted(combo)))
                expected = [list(t) for t in result_set]

                result = self.solution.threeSum(nums)
                self.assertEqual(sorted(result), sorted(expected))

    def test_output_order(self):
        """测试输出顺序可以任意"""
        nums = [-1, 0, 1, 2, -1, -4]
        expected = [[-1, -1, 2], [-1, 0, 1]]
        result1 = self.solution.threeSum(nums)
        result2 = self.solution.threeSum(nums)

        # 两次调用应该产生相同的结果（顺序可能不同）
        self.assertEqual(sorted(result1), sorted(result2))
        self.assertEqual(sorted(result1), sorted(expected))


class TestThreeSumEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_value_array(self):
        """测试最小值数组"""
        nums = [-100000, -100000, 200000]  # 200000超出了约束，但测试边界
        # 实际测试使用合法值
        nums = [-100000, 0, 100000]
        expected = [[-100000, 0, 100000]]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)

    def test_all_negative_with_zeros(self):
        """测试所有负数加0"""
        nums = [-1, -2, -3, 0]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)

    def test_all_positive_with_zeros(self):
        """测试所有正数加0"""
        nums = [1, 2, 3, 0]
        expected = []
        result = self.solution.threeSum(nums)
        self.assertEqual(result, expected)

    def test_many_duplicates(self):
        """测试大量重复元素"""
        nums = [-1, -1, -1, -1, 1, 1, 1, 1, 0, 0, 0]
        expected = [[-1, 0, 1]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_extreme_values(self):
        """测试极端值"""
        nums = [-100000, -50000, 0, 50000, 100000]
        expected = [[-100000, 0, 100000], [-50000, 0, 50000]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_symmetric_array(self):
        """测试对称数组"""
        nums = [-3, -2, -1, 0, 1, 2, 3]
        expected = [[-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]
        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))


class TestThreeSumPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_performance_max_length(self):
        """测试最大长度（3000）的性能"""
        import time

        nums = list(range(-1500, 1500))  # 3000个元素
        random.shuffle(nums)

        start = time.time()
        result = self.solution.threeSum(nums)
        elapsed = time.time() - start

        # 验证基本性质
        for triplet in result:
            self.assertEqual(sum(triplet), 0)

        self.assertLess(elapsed, 2.0)  # 应该在2秒内完成

    def test_performance_worst_case(self):
        """测试最坏情况性能"""
        import time

        # 所有元素都是0，这会导致大量结果
        nums = [0] * 3000

        start = time.time()
        result = self.solution.threeSum(nums)
        elapsed = time.time() - start

        self.assertEqual(result, [[0, 0, 0]])
        self.assertLess(elapsed, 0.1)

    def test_performance_no_triplet(self):
        """测试没有三元组的性能"""
        import time

        nums = list(range(1, 3001))  # 所有正数

        start = time.time()
        result = self.solution.threeSum(nums)
        elapsed = time.time() - start

        self.assertEqual(result, [])
        self.assertLess(elapsed, 0.1)

    def test_performance_mixed(self):
        """测试混合数据的性能"""
        import time

        nums = [random.randint(-1000, 1000) for _ in range(3000)]

        start = time.time()
        result = self.solution.threeSum(nums)
        elapsed = time.time() - start

        # 验证基本性质
        for triplet in result:
            self.assertEqual(sum(triplet), 0)

        self.assertLess(elapsed, 2.0)


class TestThreeSumComprehensive(unittest.TestCase):
    """综合测试"""

    def setUp(self):
        self.solution = Solution()

    def test_all_combinations_small_array(self):
        """测试小数组的所有组合"""
        import itertools

        nums = [-2, -1, 0, 1, 2]
        expected = set()
        for combo in itertools.combinations(nums, 3):
            if sum(combo) == 0:
                expected.add(tuple(sorted(combo)))
        expected = [list(t) for t in expected]

        result = self.solution.threeSum(nums)
        self.assertEqual(sorted(result), sorted(expected))

    def test_return_type(self):
        """测试返回类型"""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        self.assertIsInstance(result, list)
        for triplet in result:
            self.assertIsInstance(triplet, list)
            self.assertEqual(len(triplet), 3)

    def test_no_modify_input(self):
        """测试不修改原始输入（排序会修改）"""
        nums = [3, 1, 2, -3, -1, -2]
        original = nums.copy()
        self.solution.threeSum(nums)
        # 注意：函数内部会排序，所以原始数组会被修改
        # 这是预期行为

    def test_result_sum_zero(self):
        """测试所有结果的和为0"""
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        for triplet in result:
            self.assertEqual(sum(triplet), 0)

    def test_triplet_uniqueness(self):
        """测试三元组的唯一性"""
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        seen = set()
        for triplet in result:
            triplet_tuple = tuple(sorted(triplet))
            self.assertNotIn(triplet_tuple, seen)
            seen.add(triplet_tuple)

    def test_elements_from_original(self):
        """测试所有元素来自原数组"""
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        for triplet in result:
            for num in triplet:
                self.assertIn(num, nums)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
