import unittest


class Solution(object):
    def isMatch(self, s, p):
        if len(p) == 0:
            return len(s) == 0

        dp = [[False for _ in range(len(p) + 1)] for _ in range(len(s) + 1)]
        dp[0][0] = True

        for index in range(1, len(dp[0])):
            if p[index - 1] == "*":
                dp[0][index] = dp[0][index - 1]

        for index_i in range(1, len(dp)):
            for index_j in range(1, len(dp[0])):
                if s[index_i - 1] == p[index_j - 1] or p[index_j - 1] == "?":
                    dp[index_i][index_j] = dp[index_i - 1][index_j - 1]
                elif p[index_j - 1] == "*":
                    dp[index_i][index_j] = (
                        dp[index_i][index_j - 1] or dp[index_i - 1][index_j]
                    )
                else:
                    dp[index_i][index_j] = False
        return dp[len(s)][len(p)]


class TestWildcardMatching(unittest.TestCase):
    def test_example1(self):
        """测试示例1: s = "aa", p = "a" """
        solution = Solution()
        s, p = "aa", "a"
        expected = False
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example2(self):
        """测试示例2: s = "aa", p = "*" """
        solution = Solution()
        s, p = "aa", "*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example3(self):
        """测试示例3: s = "cb", p = "?a" """
        solution = Solution()
        s, p = "cb", "?a"
        expected = False
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example4(self):
        """测试示例4: s = "adceb", p = "*a*b" """
        solution = Solution()
        s, p = "adceb", "*a*b"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example5(self):
        """测试示例5: s = "acdcb", p = "a*c?b" """
        solution = Solution()
        s, p = "acdcb", "a*c?b"
        expected = False
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_strings(self):
        """测试空字符串和空模式"""
        solution = Solution()
        s, p = "", ""
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_string_with_star(self):
        """测试空字符串和*模式"""
        solution = Solution()
        s, p = "", "*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_string_with_multiple_stars(self):
        """测试空字符串和多个*模式"""
        solution = Solution()
        s, p = "", "***"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_string_with_non_matching_pattern(self):
        """测试空字符串和非匹配模式"""
        solution = Solution()
        s, p = "", "a"
        expected = False
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_single_character_match(self):
        """测试单字符匹配"""
        solution = Solution()
        test_cases = [
            ("a", "a", True),
            ("a", "b", False),
            ("a", "?", True),
            ("a", "*", True),
            ("a", "a*", True),
            ("a", "*a", True),
            ("a", "a?", False),
            ("a", "?a", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_question_mark_operator(self):
        """测试?匹配任意单个字符"""
        solution = Solution()
        test_cases = [
            ("a", "?", True),
            ("b", "?", True),
            ("ab", "??", True),
            ("ab", "?", False),
            ("abc", "???", True),
            ("abc", "????", False),
            ("abc", "?b?", True),
            ("abc", "?c?", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_star_operator(self):
        """测试*匹配任意序列"""
        solution = Solution()
        test_cases = [
            ("", "*", True),
            ("a", "*", True),
            ("aa", "*", True),
            ("aaa", "*", True),
            ("ab", "*", True),
            ("abc", "*", True),
            ("abc", "a*", True),
            ("abc", "*c", True),
            ("abc", "a*c", True),
            ("abc", "*b*", True),
            ("abc", "*d*", False),
            ("abc", "a*b*c", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_combination_of_operators(self):
        """测试?和*的组合"""
        solution = Solution()
        test_cases = [
            ("abc", "a?c", True),
            ("abc", "?b?", True),
            ("abc", "*?", True),
            ("abc", "?*", True),
            ("abc", "*?*", True),
            ("abc", "a*?", True),
            ("abc", "?*c", True),
            ("abc", "a?*", True),
            ("abc", "*b?", True),
            ("abc", "a*b?", False),
            ("abcd", "a*d", True),
            ("abcd", "a*c", False),
            ("abcd", "a*d?", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_multiple_stars(self):
        """测试多个*"""
        solution = Solution()
        test_cases = [
            ("abc", "**", True),
            ("abc", "***", True),
            ("abc", "a**c", True),
            ("abc", "a***c", True),
            ("abc", "*a*b*c*", True),
            ("abc", "*a*d*", False),
            ("abc", "**a**b**c**", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_long_strings(self):
        """测试长字符串"""
        solution = Solution()
        s = "a" * 100
        p = "*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_complex_patterns(self):
        """测试复杂模式"""
        solution = Solution()
        test_cases = [
            ("abcdef", "a*c*f", True),
            ("abcdef", "a*d*f", True),
            ("abcdef", "a*e*f", False),
            ("abcdef", "a?c*e*f", True),
            ("abcdef", "*", True),
            ("abcdef", "??????", True),
            ("abcdef", "????", False),
            ("abcdef", "a?c?e?", True),
            ("abcdef", "a?c?f?", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_edge_cases(self):
        """测试边缘情况"""
        solution = Solution()
        test_cases = [
            ("aa", "a", False),
            ("aa", "*", True),
            ("aa", "a*", True),
            ("aa", "*a", True),
            ("aa", "a*a", True),
            ("aa", "*a*", True),
            ("ab", "a*", True),
            ("ab", "*b", True),
            ("ab", "*", True),
            ("ab", "?", False),
            ("ab", "??", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_pattern_with_only_stars(self):
        """测试只有*的模式"""
        solution = Solution()
        for i in range(1, 10):
            p = "*" * i
            for s in ["", "a", "ab", "abc", "a" * 100]:
                with self.subTest(s=s, p=p):
                    self.assertTrue(solution.isMatch(s, p))

    def test_pattern_with_only_question_marks(self):
        """测试只有?的模式"""
        solution = Solution()
        test_cases = [
            ("a", "?", True),
            ("ab", "??", True),
            ("abc", "???", True),
            ("abc", "????", False),
            ("abc", "??", False),
            ("abcd", "????", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_case_sensitivity(self):
        """测试大小写敏感性"""
        solution = Solution()
        test_cases = [
            ("abc", "ABC", False),
            ("ABC", "abc", False),
            ("abc", "aBc", False),
            ("abc", "a?c", True),
            ("ABC", "A?C", True),
            ("abc", "*", True),
            ("ABC", "*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_unicode_characters(self):
        """测试Unicode字符"""
        solution = Solution()
        test_cases = [
            ("你好", "你好", True),
            ("你好", "你?", True),
            ("你好", "*", True),
            ("你好", "?好", True),
            ("你好世界", "你*界", True),
            ("你好世界", "你?世界", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_very_long_pattern(self):
        """测试很长的模式"""
        solution = Solution()
        s = "abc" * 100
        p = "*" + "abc" * 50 + "*" + "abc" * 50 + "*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_greedy_matching(self):
        """测试贪心匹配行为"""
        solution = Solution()
        test_cases = [
            ("abcd", "a*d", True),
            ("abcd", "a*c", False),
            ("abcd", "*b*d", True),
            ("abcd", "*b*c", False),
            ("abcde", "*b*d*", True),
            ("abcde", "*b*e", True),
            ("abcde", "*c*e", True),
            ("abcde", "*c*d", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_leading_trailing_stars(self):
        """测试开头和结尾的*"""
        solution = Solution()
        test_cases = [
            ("abc", "*abc", True),
            ("abc", "abc*", True),
            ("abc", "*abc*", True),
            ("abc", "*ab", True),
            ("abc", "bc*", True),
            ("abc", "*ab*", True),
            ("abc", "*bc*", True),
            ("abc", "*b*", True),
            ("abc", "*a*", True),
            ("abc", "*c*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_pattern_with_escaping(self):
        """测试转义（虽然不支持）"""
        solution = Solution()
        # '*' 和 '?' 在字符串中就是通配符，不需要转义
        test_cases = [
            ("*", "*", True),  # *匹配*
            ("?", "?", True),  # ?匹配?
            ("*", "\\*", False),  # 不支持转义
            ("?", "\\?", False),  # 不支持转义
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)


if __name__ == "__main__":
    unittest.main()
