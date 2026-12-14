import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def longestConsecutive(self, nums):
        result = 0
        nums = set(nums)

        for num in nums:
            if num - 1 not in nums:
                curr = num
                length = 1

                while curr + 1 in nums:
                    curr += 1
                    length += 1
                result = max(result, length)
        return result


class TestLongestConsecutive(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: [100,4,200,1,3,2]"""
        nums = [100, 4, 200, 1, 3, 2]
        expected = 4
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_example_2(self):
        """测试示例 2: [0,3,7,2,5,8,4,6,0,1]"""
        nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
        expected = 9
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_example_3(self):
        """测试示例 3: [1,0,1,2] (包含重复元素)"""
        nums = [1, 0, 1, 2]
        expected = 3
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_empty_array(self):
        """边界测试: 空数组"""
        nums = []
        expected = 0
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_single_element(self):
        """边界测试: 只有一个元素"""
        nums = [5]
        expected = 1
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_no_consecutive(self):
        """测试: 没有连续元素"""
        nums = [10, 20, 30]
        expected = 1
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_negative_numbers(self):
        """测试: 包含负数的连续序列"""
        nums = [-2, -1, 0, 1, 5, 6]
        expected = 4  # [-2, -1, 0, 1]
        self.assertEqual(self.solution.longestConsecutive(nums), expected)

    def test_all_duplicates(self):
        """测试: 所有元素都相同"""
        nums = [7, 7, 7, 7]
        expected = 1
        self.assertEqual(self.solution.longestConsecutive(nums), expected)


if __name__ == "__main__":
    unittest.main()
