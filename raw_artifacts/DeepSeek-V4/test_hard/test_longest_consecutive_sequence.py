import unittest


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
    def test_example1(self):
        """测试示例1：包含连续序列[1,2,3,4]"""
        solution = Solution()
        nums = [100, 4, 200, 1, 3, 2]
        expected = 4
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_example2(self):
        """测试示例2：包含0-8的连续序列"""
        solution = Solution()
        nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
        expected = 9
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_example3(self):
        """测试示例3：包含重复元素"""
        solution = Solution()
        nums = [1, 0, 1, 2]
        expected = 3
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_empty_array(self):
        """测试空数组"""
        solution = Solution()
        nums = []
        expected = 0
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_single_element(self):
        """测试单个元素"""
        solution = Solution()
        nums = [5]
        expected = 1
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_all_duplicates(self):
        """测试所有元素相同"""
        solution = Solution()
        nums = [1, 1, 1, 1]
        expected = 1
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_no_consecutive(self):
        """测试没有连续元素"""
        solution = Solution()
        nums = [10, 20, 30, 40]
        expected = 1
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_negative_numbers(self):
        """测试负数"""
        solution = Solution()
        nums = [-5, -4, -3, -2, -1, 0, 1]
        expected = 7
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_mixed_positive_negative(self):
        """测试混合正负数"""
        solution = Solution()
        nums = [-2, -1, 0, 1, 2, 100, 101, 102]
        expected = 5
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_large_range(self):
        """测试大范围数字"""
        solution = Solution()
        nums = list(range(-1000, 1001))  # 2001个连续数字
        expected = 2001
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_discontinuous_with_long_sequence(self):
        """测试包含多个序列，其中有一个最长"""
        solution = Solution()
        nums = [1, 2, 3, 10, 11, 12, 13, 14, 15, 20, 21, 22]
        expected = 6  # 10-15
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_zero_and_duplicates(self):
        """测试包含0和重复元素"""
        solution = Solution()
        nums = [0, 0, -1, -1, 1, 1, 2, 2]
        expected = 4  # -1, 0, 1, 2
        self.assertEqual(solution.longestConsecutive(nums), expected)

    def test_large_numbers(self):
        """测试大数字（约束范围内）"""
        solution = Solution()
        nums = [10**9, 10**9 - 1, 10**9 - 2, 10**9 - 3]
        expected = 4
        self.assertEqual(solution.longestConsecutive(nums), expected)


if __name__ == "__main__":
    unittest.main()
