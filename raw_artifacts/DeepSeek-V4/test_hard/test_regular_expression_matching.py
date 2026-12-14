import unittest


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


class TestRegularExpressionMatching(unittest.TestCase):
    def test_example1(self):
        """测试示例1: s = "aa", p = "a" """
        solution = Solution()
        s, p = "aa", "a"
        expected = False
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example2(self):
        """测试示例2: s = "aa", p = "a*" """
        solution = Solution()
        s, p = "aa", "a*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example3(self):
        """测试示例3: s = "ab", p = ".*" """
        solution = Solution()
        s, p = "ab", ".*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example4(self):
        """测试示例4: s = "aab", p = "c*a*b" """
        solution = Solution()
        s, p = "aab", "c*a*b"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_example5(self):
        """测试示例5: s = "mississippi", p = "mis*is*p*." """
        solution = Solution()
        s, p = "mississippi", "mis*is*p*."
        expected = False
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_strings(self):
        """测试空字符串和空模式"""
        solution = Solution()
        s, p = "", ""
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_string_with_star_pattern(self):
        """测试空字符串和带*的模式"""
        solution = Solution()
        s, p = "", "a*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_empty_string_with_complex_pattern(self):
        """测试空字符串和复杂模式"""
        solution = Solution()
        s, p = "", "a*b*c*"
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
            ("a", ".", True),
            ("a", "a*", True),
            ("a", ".*", True),
            ("a", "a.", False),
            ("a", "aa*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_dot_operator(self):
        """测试点号匹配任意单个字符"""
        solution = Solution()
        test_cases = [
            ("a", ".", True),
            ("b", ".", True),
            ("ab", "..", True),
            ("ab", ".", False),
            ("abc", "...", True),
            ("abc", "....", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_star_operator(self):
        """测试星号操作符"""
        solution = Solution()
        test_cases = [
            ("", "a*", True),
            ("a", "a*", True),
            ("aa", "a*", True),
            ("aaa", "a*", True),
            ("b", "a*", False),
            ("", ".*", True),
            ("a", ".*", True),
            ("abc", ".*", True),
            ("a", "a*a", True),
            ("aa", "a*a", True),
            ("aaa", "a*a", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_combination_of_dot_and_star(self):
        """测试点号和星号的组合"""
        solution = Solution()
        test_cases = [
            ("aa", "a*", True),
            ("aa", ".*", True),
            ("ab", ".*", True),
            ("ab", "a.*", True),
            ("ab", ".*b", True),
            ("ab", "a*b", True),
            ("ab", "a*.*", True),
            ("abc", ".*c", True),
            ("abcd", ".*d", True),
            ("abc", ".*c", True),
            ("abc", ".*b", False),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_complex_patterns(self):
        """测试复杂模式"""
        solution = Solution()
        test_cases = [
            ("a", "ab*", True),
            ("ab", "ab*", True),
            ("abb", "ab*", True),
            ("abbb", "ab*", True),
            ("ab", "a*b*", True),
            ("aabb", "a*b*", True),
            ("a", "a*b*", True),
            ("b", "a*b*", True),
            ("c", "a*b*", False),
            ("aaa", "a*a", True),
            ("aaaa", "a*a", True),
            ("aaaab", "a*ab", True),
            ("aaaab", "a*a*b", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_edge_cases(self):
        """测试边缘情况"""
        solution = Solution()
        test_cases = [
            ("a", "a*a*", True),
            ("a", "a*a", True),
            ("aa", "a*a", True),
            ("aaa", "a*a", True),
            ("a", "a*.", False),
            ("a", ".*.", True),
            ("ab", ".*.", True),
            ("abc", ".*.", True),
            ("", "a*b*", True),
            ("", ".*", True),
            ("", "a*.*", True),
            ("a", ".*a*", True),
            ("b", ".*a*", True),
            ("", "a*a*b*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_long_strings(self):
        """测试长字符串"""
        solution = Solution()
        s = "a" * 100
        p = "a*" + "b*"
        expected = True
        self.assertEqual(solution.isMatch(s, p), expected)

    def test_very_complex_pattern(self):
        """测试非常复杂的模式"""
        solution = Solution()
        test_cases = [
            ("a", ".*..a*", False),
            ("aaaa", "a*.", True),
            ("aaaa", "a*...", True),
            ("aaaa", "a*...a", True),
            ("aaaaaaaaaa", "a*a*a*", True),
            ("ab", ".*ab", True),
            ("abcd", ".*cd", True),
            ("abcd", ".*bc", False),
            ("abcde", ".*.*e", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_pattern_with_multiple_stars(self):
        """测试包含多个星号的模式"""
        solution = Solution()
        test_cases = [
            ("aaa", "a*a*a*", True),
            ("abc", "a*b*c*", True),
            ("aabbcc", "a*b*c*", True),
            ("abc", "a*a*a*", False),
            ("abc", "a*b*c*d*", True),
            ("abcd", "a*b*c*d*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_pattern_with_leading_star(self):
        """测试以星号开头的模式"""
        solution = Solution()
        test_cases = [
            ("a", "*a", False),  # 无效模式，但算法可能会处理
            ("a", "a*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_greedy_matching(self):
        """测试贪心匹配行为"""
        solution = Solution()
        test_cases = [
            ("aaa", "a*aa", True),  # a*匹配一个a
            ("aaaa", "a*aa", True),  # a*匹配两个a
            ("aaaaa", "a*aa", True),  # a*匹配三个a
            ("aaaa", "a*a*a", True),
            ("aaaa", "a*aaa", True),
            ("aaaaa", "a*aaaa", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)

    def test_pattern_ending_with_star(self):
        """测试以星号结尾的模式"""
        solution = Solution()
        test_cases = [
            ("a", "a*", True),
            ("aa", "a*", True),
            ("ab", "a*", False),
            ("abc", "a*b*c*", True),
            ("", "a*", True),
        ]
        for s, p, expected in test_cases:
            with self.subTest(s=s, p=p):
                self.assertEqual(solution.isMatch(s, p), expected)


if __name__ == "__main__":
    unittest.main()
