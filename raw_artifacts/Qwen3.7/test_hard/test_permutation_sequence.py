import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def getPermutation(self, n, k):
        nums = []
        for index in range(1, n + 1):
            nums.append(index)

        def permute(nums):
            if len(nums) == 0:
                return []
            if len(nums) == 1:
                return [nums]

            result = []
            for index in range(len(nums)):
                for p in permute(nums[0:index] + nums[index + 1 :]):
                    result.append([nums[index]] + p)

            return result

        value = permute(nums)[k - 1]
        result = ""
        for val in value:
            result += str(val)
        return result


class TestGetPermutation(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例: n=3, k=3"""
        n, k = 3, 3
        expected = "213"  # 123, 132, 213
        self.assertEqual(self.solution.getPermutation(n, k), expected)

    def test_first_permutation(self):
        """测试: 获取第一个排列 (k=1)"""
        n, k = 3, 1
        expected = "123"
        self.assertEqual(self.solution.getPermutation(n, k), expected)

    def test_last_permutation(self):
        """测试: 获取最后一个排列 (k = n!)"""
        n, k = 3, 6
        expected = "321"
        self.assertEqual(self.solution.getPermutation(n, k), expected)

    def test_n_equals_1(self):
        """边界测试: n=1"""
        n, k = 1, 1
        expected = "1"
        self.assertEqual(self.solution.getPermutation(n, k), expected)

    def test_n_equals_4(self):
        """测试: n=4, k=9"""
        n, k = 4, 9
        # 4! = 24 种排列
        # 以 2 开头的排列有 3! = 6 种 (第7到第12个)
        # 第9个是以 2 开头的第3个排列: 2314
        expected = "2314"
        self.assertEqual(self.solution.getPermutation(n, k), expected)

    def test_n_equals_2(self):
        """测试: n=2"""
        n, k = 2, 2
        expected = "21"
        self.assertEqual(self.solution.getPermutation(n, k), expected)


if __name__ == "__main__":
    unittest.main()
