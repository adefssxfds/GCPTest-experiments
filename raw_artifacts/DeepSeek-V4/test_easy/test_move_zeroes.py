import unittest
from typing import List
import random
import copy


def move_zeroes(nums: List[int]) -> None:
    if not nums:
        return
    write_index = 0
    for read_index in range(len(nums)):
        if nums[read_index] != 0:
            nums[write_index] = nums[read_index]
            write_index += 1
    for i in range(write_index, len(nums)):
        nums[i] = 0


def move_zeroes_optimal(nums: List[int]) -> None:
    if not nums:
        return
    left = 0
    for right in range(len(nums)):
        if nums[right] != 0:
            if left != right:
                nums[left], nums[right] = nums[right], nums[left]
            left += 1


def move_zeroes_stable(nums: List[int]) -> None:
    if not nums:
        return
    non_zero_count = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[non_zero_count] = nums[i]
            non_zero_count += 1

    for i in range(non_zero_count, len(nums)):
        nums[i] = 0


def move_zeroes_two_pass(nums: List[int]) -> None:
    if not nums:
        return
    non_zeros = []
    zero_count = 0

    for num in nums:
        if num != 0:
            non_zeros.append(num)
        else:
            zero_count += 1
    for i in range(len(non_zeros)):
        nums[i] = non_zeros[i]

    for i in range(len(non_zeros), len(nums)):
        nums[i] = 0


class TestMoveZeroes(unittest.TestCase):
    """测试移动零问题"""

    def test_given_examples(self):
        """测试题目给出的示例"""
        # Example 1
        nums = [0, 1, 0, 3, 12]
        expected = [1, 3, 12, 0, 0]

        nums1 = nums.copy()
        move_zeroes(nums1)
        self.assertEqual(nums1, expected)

        nums2 = nums.copy()
        move_zeroes_optimal(nums2)
        self.assertEqual(nums2, expected)

        nums3 = nums.copy()
        move_zeroes_stable(nums3)
        self.assertEqual(nums3, expected)

        nums4 = nums.copy()
        move_zeroes_two_pass(nums4)
        self.assertEqual(nums4, expected)

        # Example 2
        nums = [0]
        expected = [0]

        nums1 = nums.copy()
        move_zeroes(nums1)
        self.assertEqual(nums1, expected)

        nums2 = nums.copy()
        move_zeroes_optimal(nums2)
        self.assertEqual(nums2, expected)

        nums3 = nums.copy()
        move_zeroes_stable(nums3)
        self.assertEqual(nums3, expected)

        nums4 = nums.copy()
        move_zeroes_two_pass(nums4)
        self.assertEqual(nums4, expected)

    def test_no_zeroes(self):
        """测试没有零的情况"""
        test_cases = [[1, 2, 3, 4, 5], [1], [1, 2, 3], [-1, -2, -3]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = nums.copy()

                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_all_zeroes(self):
        """测试全是零的情况"""
        test_cases = [[0], [0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = nums.copy()

                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_zeroes_at_beginning(self):
        """测试零在开头的情况"""
        test_cases = [
            ([0, 1, 2, 3], [1, 2, 3, 0]),
            ([0, 0, 1, 2, 3], [1, 2, 3, 0, 0]),
            ([0, 0, 0, 1], [1, 0, 0, 0]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums, expected=expected):
                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_zeroes_at_end(self):
        """测试零在结尾的情况"""
        test_cases = [
            ([1, 2, 3, 0], [1, 2, 3, 0]),
            ([1, 2, 3, 0, 0], [1, 2, 3, 0, 0]),
            ([1, 0, 0, 0], [1, 0, 0, 0]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums, expected=expected):
                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_zeroes_in_middle(self):
        """测试零在中间的情况"""
        test_cases = [
            ([1, 0, 2, 3], [1, 2, 3, 0]),
            ([1, 2, 0, 3, 4], [1, 2, 3, 4, 0]),
            ([1, 0, 2, 0, 3], [1, 2, 3, 0, 0]),
            ([1, 0, 0, 2, 3], [1, 2, 3, 0, 0]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums, expected=expected):
                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_negative_numbers(self):
        """测试负数"""
        test_cases = [
            ([0, -1, 0, -3, 12], [-1, -3, 12, 0, 0]),
            ([0, -1, -2, -3], [-1, -2, -3, 0]),
            ([1, 0, -2, 3, 0, -4], [1, -2, 3, -4, 0, 0]),
        ]

        for nums, expected in test_cases:
            with self.subTest(nums=nums, expected=expected):
                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_large_values(self):
        """测试大值"""
        nums = [0, 2**31 - 1, 0, -(2**31), 0]
        expected = [2**31 - 1, -(2**31), 0, 0, 0]

        nums1 = nums.copy()
        move_zeroes(nums1)
        self.assertEqual(nums1, expected)

        nums2 = nums.copy()
        move_zeroes_optimal(nums2)
        self.assertEqual(nums2, expected)

        nums3 = nums.copy()
        move_zeroes_stable(nums3)
        self.assertEqual(nums3, expected)

        nums4 = nums.copy()
        move_zeroes_two_pass(nums4)
        self.assertEqual(nums4, expected)

    def test_single_element(self):
        """测试单元素数组"""
        test_cases = [[0], [1], [-5], [2**31 - 1]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                expected = nums.copy()

                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_random_arrays(self):
        """测试随机数组"""
        random.seed(42)

        for _ in range(50):
            n = random.randint(1, 100)
            nums = [random.randint(-100, 100) for _ in range(n)]

            # 手动计算期望结果
            expected = [x for x in nums if x != 0] + [0] * nums.count(0)

            with self.subTest(nums=nums[:5]):  # 只显示前几个元素
                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1, expected)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2, expected)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3, expected)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4, expected)

    def test_order_of_non_zero_elements(self):
        """测试非零元素的相对顺序保持不变"""
        test_cases = [
            [0, 1, 0, 2, 0, 3, 0, 4],
            [5, 0, 4, 0, 3, 0, 2, 0, 1],
            [1, 0, 2, 0, 3, 0, 4, 0, 5],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                # 提取非零元素
                non_zero_original = [x for x in nums if x != 0]

                nums1 = nums.copy()
                move_zeroes(nums1)
                non_zero_result = [x for x in nums1 if x != 0]
                self.assertEqual(non_zero_result, non_zero_original)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                non_zero_result = [x for x in nums2 if x != 0]
                self.assertEqual(non_zero_result, non_zero_original)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                non_zero_result = [x for x in nums3 if x != 0]
                self.assertEqual(non_zero_result, non_zero_original)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                non_zero_result = [x for x in nums4 if x != 0]
                self.assertEqual(non_zero_result, non_zero_original)

    def test_in_place_modification(self):
        """测试原地修改（不创建新数组）"""
        nums = [0, 1, 0, 3, 12]

        # 方法1返回None
        result1 = move_zeroes(nums.copy())
        self.assertIsNone(result1)

        result2 = move_zeroes_optimal(nums.copy())
        self.assertIsNone(result2)

        result3 = move_zeroes_stable(nums.copy())
        self.assertIsNone(result3)

        result4 = move_zeroes_two_pass(nums.copy())
        self.assertIsNone(result4)

    def test_consistency_between_methods(self):
        """测试所有方法的一致性"""
        test_cases = [
            [0, 1, 0, 3, 12],
            [0],
            [1, 2, 3],
            [0, 0, 0],
            [0, 0, 1, 0, 2, 0, 3],
            [1, 0, 2, 0, 3, 0, 4],
            [0, -1, 0, -2, -3],
            [0, 1, 0, -2, 3, 0, -4],
        ]

        for nums in test_cases:
            with self.subTest(nums=nums):
                nums1 = nums.copy()
                nums2 = nums.copy()
                nums3 = nums.copy()
                nums4 = nums.copy()

                move_zeroes(nums1)
                move_zeroes_optimal(nums2)
                move_zeroes_stable(nums3)
                move_zeroes_two_pass(nums4)

                self.assertEqual(nums1, nums2)
                self.assertEqual(nums2, nums3)
                self.assertEqual(nums3, nums4)

    def test_performance(self):
        """测试性能"""
        import time

        n = 10000
        nums = [0] * (n // 2) + list(range(n // 2))
        random.seed(42)
        random.shuffle(nums)

        # 测试所有方法
        start = time.time()
        nums1 = nums.copy()
        move_zeroes(nums1)
        time1 = time.time() - start

        start = time.time()
        nums2 = nums.copy()
        move_zeroes_optimal(nums2)
        time2 = time.time() - start

        start = time.time()
        nums3 = nums.copy()
        move_zeroes_stable(nums3)
        time3 = time.time() - start

        start = time.time()
        nums4 = nums.copy()
        move_zeroes_two_pass(nums4)
        time4 = time.time() - start

        # 所有结果应该相同
        self.assertEqual(nums1, nums2)
        self.assertEqual(nums2, nums3)
        self.assertEqual(nums3, nums4)

        # 所有方法应该在合理时间内完成（< 0.01秒）
        self.assertLess(time1, 0.01)
        self.assertLess(time2, 0.01)
        self.assertLess(time3, 0.01)
        self.assertLess(time4, 0.01)

    def test_max_constraints(self):
        """测试最大约束：n=10^4"""
        n = 10000
        nums = list(range(n))
        # 插入一些零
        for i in range(0, n, 10):
            nums[i] = 0
        random.seed(42)
        random.shuffle(nums)

        expected = [x for x in nums if x != 0] + [0] * nums.count(0)

        nums1 = nums.copy()
        move_zeroes(nums1)
        self.assertEqual(nums1, expected)

        nums2 = nums.copy()
        move_zeroes_optimal(nums2)
        self.assertEqual(nums2, expected)

        nums3 = nums.copy()
        move_zeroes_stable(nums3)
        self.assertEqual(nums3, expected)

        nums4 = nums.copy()
        move_zeroes_two_pass(nums4)
        self.assertEqual(nums4, expected)

    def test_empty_array_edge_case(self):
        """测试空数组（虽然约束说至少1个元素）"""
        nums = []
        move_zeroes(nums)
        self.assertEqual(nums, [])

        nums = []
        move_zeroes_optimal(nums)
        self.assertEqual(nums, [])

        nums = []
        move_zeroes_stable(nums)
        self.assertEqual(nums, [])

        nums = []
        move_zeroes_two_pass(nums)
        self.assertEqual(nums, [])

    def test_zero_count_preserved(self):
        """测试零的总数保持不变"""
        test_cases = [[0, 1, 0, 3, 12], [0, 0, 0], [1, 2, 3], [0, 1, 0, 2, 0, 3]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                zero_count = nums.count(0)

                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(nums1.count(0), zero_count)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(nums2.count(0), zero_count)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(nums3.count(0), zero_count)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums4.count(0), zero_count)

    def test_array_length_unchanged(self):
        """测试数组长度保持不变"""
        test_cases = [[0, 1, 0, 3, 12], [0], [1, 2, 3], [0, 0, 0], [0, 1, 0, 2, 0, 3]]

        for nums in test_cases:
            with self.subTest(nums=nums):
                original_length = len(nums)

                nums1 = nums.copy()
                move_zeroes(nums1)
                self.assertEqual(len(nums1), original_length)

                nums2 = nums.copy()
                move_zeroes_optimal(nums2)
                self.assertEqual(len(nums2), original_length)

                nums3 = nums.copy()
                move_zeroes_stable(nums3)
                self.assertEqual(len(nums3), original_length)

                nums4 = nums.copy()
                move_zeroes_two_pass(nums4)
                self.assertEqual(len(nums4), original_length)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
