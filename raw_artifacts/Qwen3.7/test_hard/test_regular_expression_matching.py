import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Solution(object):
    def isMatch(self, s, p):
        dp = [[False for _ in range(len(p) + 1)] for _ in range(len(s) + 1)]
        dp[0][0] = True

        for index in range(1, len(dp[0])):
            if p[index - 1] == "*":
                dp[0][index] = dp[0][index - 2]

        for index_i in range(1, len(dp)):
            for index_j in range(1, len(dp[0])):
                if s[index_i - 1] == p[index_j - 1] or p[index_j - 1] == ".":
                    dp[index_i][index_j] = dp[index_i - 1][index_j - 1]
                elif p[index_j - 1] == "*":
                    dp[index_i][index_j] = dp[index_i][index_j - 2]

                    if s[index_i - 1] == p[index_j - 2] or p[index_j - 2] == ".":
                        dp[index_i][index_j] = (
                            dp[index_i - 1][index_j] or dp[index_i][index_j]
                        )
                else:
                    dp[index_i][index_j] = False

        return dp[len(s)][len(p)]


class TestIsMatch(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_basic_match(self):
        """基础测试: 普通字符匹配"""
        self.assertTrue(self.solution.isMatch("aa", "a*"))
        self.assertTrue(self.solution.isMatch("aaa", "a*"))

    def test_dot_match(self):
        """测试: '.' 匹配任意单字符"""
        self.assertTrue(self.solution.isMatch("abc", "a.c"))
        self.assertTrue(self.solution.isMatch("abcd", "a..d"))

    def test_star_zero_match(self):
        """测试: '*' 匹配 0 次"""
        self.assertTrue(self.solution.isMatch("aab", "c*a*b"))
        self.assertTrue(self.solution.isMatch("a", "ab*"))

    def test_star_multiple_match(self):
        """测试: '*' 匹配多次"""
        self.assertTrue(self.solution.isMatch("aabb", "a*b*"))
        self.assertTrue(self.solution.isMatch("mississippi", "mis*is*p*."))

    def test_no_match(self):
        """测试: 无法匹配的情况"""
        self.assertFalse(self.solution.isMatch("aa", "a"))
        self.assertFalse(self.solution.isMatch("ab", ".*c"))

    def test_empty_string(self):
        """边界测试: 空字符串"""
        self.assertTrue(self.solution.isMatch("", ""))
        self.assertTrue(self.solution.isMatch("", "a*"))
        self.assertFalse(self.solution.isMatch("", "a"))

    def test_complex_patterns(self):
        """测试: 复杂的混合模式"""
        self.assertTrue(self.solution.isMatch("aabcbcbc", "a*.*b*c*"))
        self.assertFalse(self.solution.isMatch("aaa", "aa"))

    def test_dot_star(self):
        """测试: '.*' 组合 (匹配任意长度的任意字符)"""
        self.assertTrue(self.solution.isMatch("abcdefg", ".*"))
        self.assertTrue(self.solution.isMatch("abc", ".*c"))


if __name__ == "__main__":
    unittest.main()
