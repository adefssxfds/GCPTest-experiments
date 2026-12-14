import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def minCut(self, s):
        if not s:
            return 0

        P = [[False for _ in range(len(s))] for _ in range(len(s))]
        cuts = [0 for _ in range(len(s))]

        for index in range(len(s)):
            P[index][index] = True

        for length in range(2, len(s) + 1):
            for i in range(len(s) - length + 1):
                j = i + length - 1
                if length == 2:
                    P[i][j] = s[i] == s[j]
                else:
                    P[i][j] = (s[i] == s[j]) and P[i + 1][j - 1]

        for index in range(len(s)):
            if P[0][index]:
                cuts[index] = 0
            else:
                cuts[index] = float("inf")
                for j in range(index):
                    if P[j + 1][index] and (cuts[index] > 1 + cuts[j]):
                        cuts[index] = 1 + cuts[j]

        return cuts[len(s) - 1]


class TestMinCut(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试示例 1: 'aab'"""
        s = "aab"
        expected = 1  # 分割为 ["aa", "b"]，需要 1 次切割
        self.assertEqual(self.solution.minCut(s), expected)

    def test_single_char(self):
        """边界测试: 单个字符"""
        s = "a"
        expected = 0
        self.assertEqual(self.solution.minCut(s), expected)

    def test_empty_string(self):
        """边界测试: 空字符串"""
        s = ""
        expected = 0
        self.assertEqual(self.solution.minCut(s), expected)

    def test_already_palindrome(self):
        """测试: 整个字符串本身就是回文"""
        s = "aba"
        expected = 0  # 不需要切割
        self.assertEqual(self.solution.minCut(s), expected)

    def test_no_palindrome(self):
        """测试: 没有任何大于1的回文子串"""
        s = "abc"
        expected = 2  # 分割为 ["a", "b", "c"]，需要 2 次切割
        self.assertEqual(self.solution.minCut(s), expected)

    def test_all_same_chars(self):
        """测试: 所有字符都相同"""
        s = "aaaa"
        expected = 0  # 整个就是回文
        self.assertEqual(self.solution.minCut(s), expected)

    def test_complex_case(self):
        """测试: 较复杂的字符串"""
        s = "aabba"
        expected = 1  # 分割为 ["aabba"] 或 ["aa", "bba"]... 实际上 "aabba" 本身就是回文
        self.assertEqual(self.solution.minCut(s), expected)

    def test_alternating_chars(self):
        """测试: 交替字符"""
        s = "ababab"
        expected = 5  # 每个字符都要分开，需要 5 次切割
        self.assertEqual(self.solution.minCut(s), expected)


if __name__ == "__main__":
    unittest.main()
