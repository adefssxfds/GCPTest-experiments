import unittest
from typing import List


class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        if len(nums) == 0:
            return []
        if len(nums) == 1:
            return [nums]

        result = []
        for index in range(len(nums)):
            for p in self.permute(nums[0:index] + nums[index+1:]):
                result.append([nums[index]] + p)

        return result


class TestPermute(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertPermutationsEqual(self, result, expected):
        """辅助方法：验证两个排列列表是否相等（不考虑顺序）"""
        # 将结果和期望都转换为排序后的元组列表，便于比较
        result_sorted = sorted([tuple(p) for p in result])
        expected_sorted = sorted([tuple(p) for p in expected])
        self.assertEqual(result_sorted, expected_sorted,
                        f"Expected {expected_sorted}, Got {result_sorted}")

    def test_example_1(self):
        """测试示例1: [1,2,3]"""
        nums = [1, 2, 3]
        expected = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
        result = self.solution.permute(nums)
        self.assertPermutationsEqual(result, expected)
        self.assertEqual(len(result), 6)  # 3! = 6

    def test_example_2(self):
        """测试示例2: [0,1]"""
        nums = [0, 1]
        expected = [[0, 1], [1, 0]]
        result = self.solution.permute(nums)
        self.assertPermutationsEqual(result, expected)
        self.assertEqual(len(result), 2)  # 2! = 2

    def test_example_3(self):
        """测试示例3: [1]"""
        nums = [1]
        expected = [[1]]
        result = self.solution.permute(nums)
        self.assertPermutationsEqual(result, expected)
        self.assertEqual(len(result), 1)  # 1! = 1

    def test_empty_array(self):
        """测试空数组: []"""
        nums = []
        expected = []
        result = self.solution.permute(nums)
        self.assertPermutationsEqual(result, expected)
        self.assertEqual(len(result), 0)

    def test_three_elements_with_negatives(self):
        """测试包含负数: [-1, 0, 1]"""
        nums = [-1, 0, 1]
        expected = [
            [-1, 0, 1], [-1, 1, 0],
            [0, -1, 1], [0, 1, -1],
            [1, -1, 0], [1, 0, -1]
        ]
        result = self.solution.permute(nums)
        self.assertPermutationsEqual(result, expected)
        self.assertEqual(len(result), 6)  # 3! = 6

    def test_four_elements(self):
        """测试4个元素: [1,2,3,4]"""
        nums = [1, 2, 3, 4]
        result = self.solution.permute(nums)
        self.assertEqual(len(result), 24)  # 4! = 24
        # 验证每个排列都包含所有元素且无重复
        for perm in result:
            self.assertEqual(sorted(perm), [1, 2, 3, 4])
        # 验证没有重复的排列
        perm_set = set(tuple(p) for p in result)
        self.assertEqual(len(perm_set), 24)

    def test_five_elements(self):
        """测试5个元素: [1,2,3,4,5]"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.permute(nums)
        self.assertEqual(len(result), 120)  # 5! = 120
        # 验证每个排列都包含所有元素
        for perm in result:
            self.assertEqual(sorted(perm), [1, 2, 3, 4, 5])
        # 验证没有重复的排列
        perm_set = set(tuple(p) for p in result)
        self.assertEqual(len(perm_set), 120)

    def test_six_elements(self):
        """测试6个元素（最大长度）: [1,2,3,4,5,6]"""
        nums = [1, 2, 3, 4, 5, 6]
        result = self.solution.permute(nums)
        self.assertEqual(len(result), 720)  # 6! = 720
        # 验证每个排列都包含所有元素
        for perm in result:
            self.assertEqual(sorted(perm), [1, 2, 3, 4, 5, 6])
        # 验证没有重复的排列
        perm_set = set(tuple(p) for p in result)
        self.assertEqual(len(perm_set), 720)

    def test_unsorted_input(self):
        """测试未排序输入: [3,1,2]"""
        nums = [3, 1, 2]
        expected = [
            [3, 1, 2], [3, 2, 1],
            [1, 3, 2], [1, 2, 3],
            [2, 3, 1], [2, 1, 3]
        ]
        result = self.solution.permute(nums)
        self.assertPermutationsEqual(result, expected)
        self.assertEqual(len(result), 6)

    def test_all_negative(self):
        """测试全负数: [-3,-2,-1]"""
        nums = [-3, -2, -1]
        result = self.solution.permute(nums)
        self.assertEqual(len(result), 6)  # 3! = 6
        # 验证每个排列都包含所有元素
        for perm in result:
            self.assertEqual(sorted(perm), [-3, -2, -1])


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Permutations 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [1, 2, 3],
        [0, 1],
        [1],
        [-1, 0, 1],
    ]

    for nums in test_cases:
        result = solution.permute(nums)
        print(f"输入: {nums}")
        print(f"输出: {result}")
        print(f"排列数量: {len(result)} (期望: {factorial(len(nums))})")
        print("-" * 40)


def factorial(n):
    """计算阶乘，用于演示"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)