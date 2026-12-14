import unittest
from typing import List
import copy


class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        index_i = len(nums) - 2
        while index_i >= 0 and nums[index_i] >= nums[index_i+1]:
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

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertNextPermutation(self, nums, expected):
        """辅助方法：验证 nextPermutation 结果"""
        nums_copy = copy.copy(nums)  # 保留原始输入用于显示
        self.solution.nextPermutation(nums)
        self.assertEqual(nums, expected, 
                        f"Input: {nums_copy}, Expected: {expected}, Got: {nums}")

    def test_example_1(self):
        """测试示例1: [1,2,3] -> [1,3,2]"""
        nums = [1, 2, 3]
        expected = [1, 3, 2]
        self.assertNextPermutation(nums, expected)

    def test_example_2(self):
        """测试示例2: [3,2,1] -> [1,2,3] (降序排列，返回升序)"""
        nums = [3, 2, 1]
        expected = [1, 2, 3]
        self.assertNextPermutation(nums, expected)

    def test_example_3(self):
        """测试示例3: [1,1,5] -> [1,5,1] (包含重复元素)"""
        nums = [1, 1, 5]
        expected = [1, 5, 1]
        self.assertNextPermutation(nums, expected)

    def test_single_element(self):
        """测试单元素数组: [1] -> [1]"""
        nums = [1]
        expected = [1]
        self.assertNextPermutation(nums, expected)

    def test_two_elements_ascending(self):
        """测试两元素升序: [1,2] -> [2,1]"""
        nums = [1, 2]
        expected = [2, 1]
        self.assertNextPermutation(nums, expected)

    def test_two_elements_descending(self):
        """测试两元素降序: [2,1] -> [1,2]"""
        nums = [2, 1]
        expected = [1, 2]
        self.assertNextPermutation(nums, expected)

    def test_already_largest_permutation(self):
        """测试已经是最大排列的情况: [4,3,2,1] -> [1,2,3,4]"""
        nums = [4, 3, 2, 1]
        expected = [1, 2, 3, 4]
        self.assertNextPermutation(nums, expected)

    def test_multiple_same_elements(self):
        """测试多个相同元素: [2,2,2] -> [2,2,2]"""
        nums = [2, 2, 2]
        expected = [2, 2, 2]
        self.assertNextPermutation(nums, expected)

    def test_pivot_in_middle(self):
        """测试枢轴在中间: [1,3,2] -> [2,1,3]"""
        nums = [1, 3, 2]
        expected = [2, 1, 3]
        self.assertNextPermutation(nums, expected)

    def test_longer_array(self):
        """测试较长数组: [1,2,3,4,5] -> [1,2,3,5,4]"""
        nums = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 5, 4]
        self.assertNextPermutation(nums, expected)

    def test_complex_case(self):
        """测试复杂情况: [1,3,5,4,2] -> [1,4,2,3,5]"""
        nums = [1, 3, 5, 4, 2]
        expected = [1, 4, 2, 3, 5]
        self.assertNextPermutation(nums, expected)

    def test_with_zeros(self):
        """测试包含0的情况: [0,1,0] -> [1,0,0]"""
        nums = [0, 1, 0]
        expected = [1, 0, 0]
        self.assertNextPermutation(nums, expected)

    def test_all_zeros(self):
        """测试全零: [0,0,0] -> [0,0,0]"""
        nums = [0, 0, 0]
        expected = [0, 0, 0]
        self.assertNextPermutation(nums, expected)

    def test_sequence_with_duplicates(self):
        """测试有重复元素的序列: [1,5,1] -> [5,1,1]"""
        nums = [1, 5, 1]
        expected = [5, 1, 1]
        self.assertNextPermutation(nums, expected)

    def test_nearly_sorted_descending(self):
        """测试接近完全降序: [5,4,3,2,1] -> [1,2,3,4,5]"""
        nums = [5, 4, 3, 2, 1]
        expected = [1, 2, 3, 4, 5]
        self.assertNextPermutation(nums, expected)

    def test_nearly_sorted_ascending(self):
        """测试接近完全升序: [1,2,3,5,4] -> [1,2,4,3,5]"""
        nums = [1, 2, 3, 5, 4]
        expected = [1, 2, 4, 3, 5]
        self.assertNextPermutation(nums, expected)


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Next Permutation 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [1, 2, 3],
        [3, 2, 1],
        [1, 1, 5],
        [1, 3, 2],
        [1, 3, 5, 4, 2],
        [1],
    ]

    for nums in test_cases:
        original = copy.copy(nums)
        solution.nextPermutation(nums)
        print(f"输入: {original} -> 输出: {nums}")

    print("=" * 60)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)