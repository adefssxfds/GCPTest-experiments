import unittest


# ================= 你的原始代码部分 =================
class Solution(object):
    def isMatch(self, s, p):
        if len(p) == 0:
            return len(s) == 0

        dp = [[False for _ in range(len(p) + 1)] for _ in range(len(s) + 1)]
        dp[0][0] = True

        # 初始化第一行：当 s 为空时，p 必须全是 '*' 才能匹配
        for index in range(1, len(dp[0])):
            if p[index - 1] == "*":
                dp[0][index] = dp[0][index - 1]

        for index_i in range(1, len(dp)):
            for index_j in range(1, len(dp[0])):
                if s[index_i - 1] == p[index_j - 1] or p[index_j - 1] == "?":
                    dp[index_i][index_j] = dp[index_i - 1][index_j - 1]
                elif p[index_j - 1] == "*":
                    # '*' 匹配空序列 (dp[i][j-1]) 或匹配至少一个字符 (dp[i-1][j])
                    dp[index_i][index_j] = (
                        dp[index_i][index_j - 1] or dp[index_i - 1][index_j]
                    )
                else:
                    dp[index_i][index_j] = False

        return dp[len(s)][len(p)]


# ================================================


# ================= 测试代码部分 =================
class TestWildcardMatching(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_basic_examples(self):
        """测试基础匹配情况"""
        self.assertTrue(self.solution.isMatch("aa", "a*"))  # * 匹配多个 a
        self.assertTrue(self.solution.isMatch("adceb", "*a*b"))  # * 匹配空和多个字符
        self.assertFalse(
            self.solution.isMatch("cb", "?a")
        )  # ? 只能匹配一个字符，且 c != a
        self.assertTrue(self.solution.isMatch("acdcb", "a*c?b"))  # 综合测试

    def test_question_mark(self):
        """测试 '?' 占位符"""
        self.assertTrue(self.solution.isMatch("abc", "???"))
        self.assertTrue(self.solution.isMatch("abc", "a?c"))
        self.assertFalse(self.solution.isMatch("abc", "??"))  # 长度不匹配

    def test_star_edge_cases(self):
        """测试 '*' 在首尾及连续出现的情况"""
        self.assertTrue(self.solution.isMatch("abc", "*"))  # 单个 * 匹配所有
        self.assertTrue(self.solution.isMatch("abc", "***"))  # 连续 * 等同于一个 *
        self.assertTrue(self.solution.isMatch("abc", "abc*"))  # 尾部 * 匹配空序列
        self.assertTrue(self.solution.isMatch("abc", "*abc"))  # 头部 * 匹配空序列
        self.assertTrue(self.solution.isMatch("", "*"))  # 空字符串被 * 匹配

    def test_empty_strings(self):
        """测试空字符串的边界情况"""
        self.assertTrue(self.solution.isMatch("", ""))  # 双空匹配
        self.assertFalse(self.solution.isMatch("a", ""))  # s 非空，p 为空
        self.assertFalse(self.solution.isMatch("", "a"))  # s 为空，p 非空且无 *
        self.assertFalse(self.solution.isMatch("", "?"))  # ? 不能匹配空字符串

    def test_exact_match_and_mismatch(self):
        """测试完全匹配与完全不匹配"""
        self.assertTrue(self.solution.isMatch("hello", "hello"))
        self.assertFalse(self.solution.isMatch("hello", "hell"))
        self.assertFalse(self.solution.isMatch("hello", "helloo"))

    def test_complex_patterns(self):
        """测试复杂且容易出错的组合模式"""
        # 多个 * 夹杂普通字符
        self.assertTrue(self.solution.isMatch("leetcode", "*l*t*c*d*"))
        self.assertFalse(
            self.solution.isMatch("leetcode", "*l*t*c*d*e*")
        )  # 注意尾部多了一个 e

        # ? 和 * 混合
        self.assertTrue(self.solution.isMatch("abcdef", "?*?*?*"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
