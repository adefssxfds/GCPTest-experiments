import unittest
from typing import List
import random


# 这里复制您提供的实现函数
def search_insert(nums: List[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left


class TestSearchInsert(unittest.TestCase):
    """测试搜索插入位置功能"""

    def test_example_1(self):
        """测试示例1: nums=[1,3,5,6], target=5 -> 2"""
        nums = [1, 3, 5, 6]
        target = 5
        self.assertEqual(search_insert(nums, target), 2)

    def test_example_2(self):
        """测试示例2: nums=[1,3,5,6], target=2 -> 1"""
        nums = [1, 3, 5, 6]
        target = 2
        self.assertEqual(search_insert(nums, target), 1)

    def test_example_3(self):
        """测试示例3: nums=[1,3,5,6], target=7 -> 4"""
        nums = [1, 3, 5, 6]
        target = 7
        self.assertEqual(search_insert(nums, target), 4)

    def test_target_found_middle(self):
        """测试目标在数组中间位置"""
        test_cases = [
            ([1, 2, 3, 4, 5], 3, 2),
            ([1, 3, 5, 7, 9], 5, 2),
            ([10, 20, 30, 40, 50], 30, 2),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 4),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_target_found_beginning(self):
        """测试目标在数组开头位置"""
        test_cases = [
            ([1, 2, 3, 4, 5], 1, 0),
            ([1, 3, 5, 7, 9], 1, 0),
            ([10, 20, 30, 40, 50], 10, 0),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1, 0),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_target_found_end(self):
        """测试目标在数组末尾位置"""
        test_cases = [
            ([1, 2, 3, 4, 5], 5, 4),
            ([1, 3, 5, 7, 9], 9, 4),
            ([10, 20, 30, 40, 50], 50, 4),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10, 9),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_target_less_than_all(self):
        """测试目标小于所有元素"""
        test_cases = [
            ([1, 3, 5, 6], 0, 0),
            ([1, 2, 3, 4, 5], 0, 0),
            ([10, 20, 30, 40, 50], 5, 0),
            ([-5, -3, -1, 1, 3], -10, 0),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_target_greater_than_all(self):
        """测试目标大于所有元素"""
        test_cases = [
            ([1, 3, 5, 6], 7, 4),
            ([1, 2, 3, 4, 5], 6, 5),
            ([10, 20, 30, 40, 50], 60, 5),
            ([-5, -3, -1, 1, 3], 10, 5),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_target_in_middle_not_found(self):
        """测试目标不存在，应该在中间插入"""
        test_cases = [
            ([1, 3, 5, 6], 2, 1),
            ([1, 3, 5, 6], 4, 2),
            ([1, 3, 5, 6], 0, 0),
            ([1, 3, 5, 6], 7, 4),
            ([1, 2, 4, 5, 6], 3, 2),
            ([1, 2, 3, 5, 6], 4, 3),
            ([1, 2, 3, 4, 6], 5, 4),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_single_element_array(self):
        """测试只有一个元素的数组"""
        test_cases = [
            ([1], 0, 0),  # 小于
            ([1], 1, 0),  # 等于
            ([1], 2, 1),  # 大于
            ([-5], -10, 0),  # 小于
            ([-5], -5, 0),  # 等于
            ([-5], 0, 1),  # 大于
            ([0], -1, 0),  # 小于
            ([0], 0, 0),  # 等于
            ([0], 1, 1),  # 大于
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_two_elements_array(self):
        """测试有两个元素的数组"""
        test_cases = [
            ([1, 3], 0, 0),  # 小于所有
            ([1, 3], 1, 0),  # 等于第一个
            ([1, 3], 2, 1),  # 在中间
            ([1, 3], 3, 1),  # 等于第二个
            ([1, 3], 4, 2),  # 大于所有
            ([-5, 5], -10, 0),  # 小于所有
            ([-5, 5], -5, 0),  # 等于第一个
            ([-5, 5], 0, 1),  # 在中间
            ([-5, 5], 5, 1),  # 等于第二个
            ([-5, 5], 10, 2),  # 大于所有
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_negative_numbers(self):
        """测试包含负数的数组"""
        test_cases = [
            ([-5, -3, -1, 1, 3], -4, 1),
            ([-5, -3, -1, 1, 3], -2, 2),
            ([-5, -3, -1, 1, 3], 0, 3),
            ([-5, -3, -1, 1, 3], 2, 4),
            ([-10, -5, 0, 5, 10], -7, 1),
            ([-10, -5, 0, 5, 10], -3, 2),
            ([-10, -5, 0, 5, 10], 3, 3),
            ([-10, -5, 0, 5, 10], 7, 4),
        ]

        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_boundary_values(self):
        """测试边界值（-10^4 和 10^4）"""
        nums = [-10000, -5000, 0, 5000, 10000]

        test_cases = [
            (-10000, 0),
            (-10001, 0),  # 小于最小值
            (10000, 4),
            (10001, 5),  # 大于最大值
            (-7500, 1),
            (-2500, 2),
            (2500, 3),
            (7500, 4),
        ]

        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_large_array(self):
        """测试大数组（10^4 个元素）"""
        # 创建从 -5000 到 4999 的数组
        nums = list(range(-5000, 5000))

        # 测试查找存在的元素
        self.assertEqual(search_insert(nums, -5000), 0)  # 第一个
        self.assertEqual(search_insert(nums, 0), 5000)  # 中间
        self.assertEqual(search_insert(nums, 4999), 9999)  # 最后一个

        # 测试插入位置
        self.assertEqual(search_insert(nums, -5001), 0)  # 小于所有
        self.assertEqual(search_insert(nums, 5000), 10000)  # 大于所有

        # 随机测试
        for _ in range(10):
            target = random.randint(-5000, 4999)
            expected = target + 5000  # 因为数组从 -5000 开始
            self.assertEqual(search_insert(nums, target), expected)

    def test_even_and_odd_lengths(self):
        """测试奇数和偶数长度的数组"""
        # 偶数长度
        nums_even = [1, 3, 5, 7, 9, 11]
        test_cases_even = [
            (0, 0),
            (1, 0),
            (2, 1),
            (3, 1),
            (4, 2),
            (5, 2),
            (6, 3),
            (7, 3),
            (8, 4),
            (9, 4),
            (10, 5),
            (11, 5),
            (12, 6),
        ]
        for target, expected in test_cases_even:
            with self.subTest(length="even", target=target):
                self.assertEqual(search_insert(nums_even, target), expected)

        # 奇数长度
        nums_odd = [1, 3, 5, 7, 9, 11, 13]
        test_cases_odd = [
            (0, 0),
            (1, 0),
            (2, 1),
            (3, 1),
            (4, 2),
            (5, 2),
            (6, 3),
            (7, 3),
            (8, 4),
            (9, 4),
            (10, 5),
            (11, 5),
            (12, 6),
            (13, 6),
            (14, 7),
        ]
        for target, expected in test_cases_odd:
            with self.subTest(length="odd", target=target):
                self.assertEqual(search_insert(nums_odd, target), expected)

    def test_duplicate_values(self):
        """测试包含重复值的数组（虽然约束说distinct，但测试鲁棒性）"""
        # 注意：虽然题目说数组包含不同的整数，但我们的实现也能处理重复值
        nums = [1, 3, 3, 5, 7]
        # 返回第一个匹配的索引
        self.assertEqual(search_insert(nums, 3), 1)
        self.assertEqual(search_insert(nums, 2), 1)
        self.assertEqual(search_insert(nums, 4), 3)
        self.assertEqual(search_insert(nums, 6), 4)

    def test_all_positive(self):
        """测试全正数数组"""
        nums = [1, 2, 4, 8, 16, 32, 64]
        test_cases = [
            (0, 0),
            (1, 0),
            (2, 1),
            (3, 2),
            (4, 2),
            (5, 3),
            (8, 3),
            (9, 4),
            (16, 4),
            (17, 5),
            (32, 5),
            (33, 6),
            (64, 6),
            (65, 7),
        ]
        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_all_negative(self):
        """测试全负数数组"""
        nums = [-64, -32, -16, -8, -4, -2, -1]
        test_cases = [
            (-65, 0),
            (-64, 0),
            (-63, 1),
            (-32, 1),
            (-31, 2),
            (-16, 2),
            (-15, 3),
            (-8, 3),
            (-7, 4),
            (-4, 4),
            (-3, 5),
            (-2, 5),
            (-1, 6),
            (0, 7),
        ]
        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_zero_present(self):
        """测试数组包含0"""
        nums = [-3, -2, -1, 0, 1, 2, 3]
        test_cases = [
            (-4, 0),
            (-3, 0),
            (-2, 1),
            (-1, 2),
            (0, 3),
            (1, 4),
            (2, 5),
            (3, 6),
            (4, 7),
        ]
        for target, expected in test_cases:
            with self.subTest(target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_random_inputs(self):
        """测试随机输入"""
        for _ in range(20):
            # 生成随机排序数组
            length = random.randint(1, 100)
            nums = sorted(random.sample(range(-1000, 1000), length))

            # 随机选择目标（可能在数组中，也可能不在）
            if random.random() < 0.5:
                # 在数组中
                target = random.choice(nums)
                expected = nums.index(target)
            else:
                # 可能不在数组中
                target = random.randint(-1000, 1000)
                # 计算期望的插入位置
                expected = 0
                while expected < len(nums) and nums[expected] < target:
                    expected += 1

            with self.subTest(nums=nums[:5] + ["..."], target=target):
                self.assertEqual(search_insert(nums, target), expected)

    def test_complexity_verification(self):
        """验证时间复杂度为 O(log n)"""
        import time

        # 测试不同规模的数据
        sizes = [10, 100, 1000, 5000, 10000]
        times = []

        for size in sizes:
            nums = list(range(size))
            target = size // 2

            start = time.time()
            for _ in range(1000):
                search_insert(nums, target)
            elapsed = time.time() - start
            times.append(elapsed)

        # 验证时间增长近似为对数增长
        # 粗略检查：规模增加100倍，时间增加应该远小于100倍
        if len(times) >= 2:
            ratio = times[-1] / times[0]
            size_ratio = sizes[-1] / sizes[0]
            # O(log n) 的增长远慢于 O(n)
            self.assertLess(ratio, size_ratio / 5)

    def test_insert_at_specific_position(self):
        """测试不同插入位置的正确性"""
        # 测试每个可能的插入位置
        nums = [1, 3, 5, 7, 9]
        for i in range(len(nums) + 1):
            if i == 0:
                target = 0
            elif i == len(nums):
                target = 10
            else:
                target = nums[i - 1] + 1

            with self.subTest(position=i):
                result = search_insert(nums, target)
                # 验证插入位置的正确性
                if result < len(nums):
                    self.assertGreater(nums[result], target)
                if result > 0:
                    self.assertLess(nums[result - 1], target)

    def test_search_insert_returns_int(self):
        """测试返回值类型为整数"""
        nums = [1, 2, 3, 4, 5]
        for target in range(-1, 7):
            result = search_insert(nums, target)
            self.assertIsInstance(result, int)
            self.assertGreaterEqual(result, 0)
            self.assertLessEqual(result, len(nums))


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
