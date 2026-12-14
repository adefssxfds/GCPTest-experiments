import unittest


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
    def test_example1(self):
        """测试示例1：单个字符"""
        solution = Solution()
        s = "a"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_example2(self):
        """测试示例2：已经是回文的字符串"""
        solution = Solution()
        s = "aba"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_example3(self):
        """测试示例3：需要切割的字符串"""
        solution = Solution()
        s = "aab"
        expected = 1  # "aa" | "b"
        self.assertEqual(solution.minCut(s), expected)

    def test_example4(self):
        """测试LeetCode官方示例：ababababab"""
        solution = Solution()
        s = "ababababab"
        expected = 4
        self.assertEqual(solution.minCut(s), expected)

    def test_empty_string(self):
        """测试空字符串"""
        solution = Solution()
        s = ""
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_single_character(self):
        """测试单字符字符串"""
        solution = Solution()
        s = "b"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_two_same_characters(self):
        """测试两个相同字符"""
        solution = Solution()
        s = "aa"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_two_different_characters(self):
        """测试两个不同字符"""
        solution = Solution()
        s = "ab"
        expected = 1
        self.assertEqual(solution.minCut(s), expected)

    def test_all_same_characters(self):
        """测试所有字符相同"""
        solution = Solution()
        s = "aaaaa"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_palindrome_with_one_cut(self):
        """测试只需一次切割的字符串"""
        solution = Solution()
        s = "abbaa"
        expected = 1  # "abba" | "a"
        self.assertEqual(solution.minCut(s), expected)

    def test_palindrome_with_two_cuts(self):
        """测试需要两次切割的字符串"""
        solution = Solution()
        s = "abcde"
        expected = 4  # 每个字符单独切割
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_palindrome(self):
        """测试复杂回文分割"""
        solution = Solution()
        s = "aabbbaa"
        expected = 1  # "aabbbaa" 本身是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_mixed_characters(self):
        """测试混合字符"""
        solution = Solution()
        s = "ababb"
        expected = 2  # "aba" | "b" | "b" 或 "a" | "bab" | "b"
        self.assertEqual(solution.minCut(s), expected)

    def test_long_palindrome(self):
        """测试长回文"""
        solution = Solution()
        s = "a" * 100 + "b" + "a" * 100
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_alternating_characters(self):
        """测试交替字符"""
        solution = Solution()
        s = "abababab"
        expected = 3  # 每个"ab"对或更少
        self.assertEqual(solution.minCut(s), expected)

    def test_reverse_pattern(self):
        """测试反向模式"""
        solution = Solution()
        s = "abcba"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_case1(self):
        """测试复杂情况1"""
        solution = Solution()
        s = "abbab"
        expected = 1  # "abba" | "b"
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_case2(self):
        """测试复杂情况2"""
        solution = Solution()
        s = "abccba"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_case3(self):
        """测试复杂情况3"""
        solution = Solution()
        s = "aabbaa"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_case4(self):
        """测试复杂情况4"""
        solution = Solution()
        s = "abacaba"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_case5(self):
        """测试复杂情况5"""
        solution = Solution()
        s = "abcddcba"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_complex_case6(self):
        """测试复杂情况6"""
        solution = Solution()
        s = "aaabbb"
        expected = 3  # "aaa" | "b" | "b" | "b" 或 "aa" | "a" | "bbb"
        self.assertEqual(solution.minCut(s), expected)

    def test_even_length_palindrome(self):
        """测试偶数长度回文"""
        solution = Solution()
        s = "abba"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_odd_length_palindrome(self):
        """测试奇数长度回文"""
        solution = Solution()
        s = "abcba"
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_non_palindrome_with_substrings(self):
        """测试非回文但有回文子串的字符串"""
        solution = Solution()
        s = "abcbm"
        expected = 2  # "a" | "bcb" | "m"
        self.assertEqual(solution.minCut(s), expected)

    def test_long_non_palindrome(self):
        """测试长非回文字符串"""
        solution = Solution()
        s = "abcdefghijklmnopqrstuvwxyz" * 10
        # 每个字符都是独立的，需要切割 n-1 次
        expected = len(s) - 1
        self.assertEqual(solution.minCut(s), expected)

    def test_edge_case_with_duplicates(self):
        """测试有重复字符的边界情况"""
        solution = Solution()
        s = "aaaabbbb"
        expected = 1  # "aaaa" | "bbbb"
        self.assertEqual(solution.minCut(s), expected)

    def test_palindromic_substrings_optimization(self):
        """测试回文子串优化"""
        solution = Solution()
        s = "ababbbabbababa"
        # 已知结果
        expected = 3
        self.assertEqual(solution.minCut(s), expected)

    def test_minimal_cuts_for_complex_string(self):
        """测试复杂字符串的最少切割"""
        solution = Solution()
        s = "aabbccdd"
        expected = 3  # "aa" | "bb" | "cc" | "dd"
        self.assertEqual(solution.minCut(s), expected)

    def test_unicode_characters(self):
        """测试Unicode字符"""
        solution = Solution()
        s = "你好世界界世好你"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_mixed_unicode_and_ascii(self):
        """测试混合Unicode和ASCII"""
        solution = Solution()
        s = "a好b好a"
        expected = 0  # 整个字符串是回文
        self.assertEqual(solution.minCut(s), expected)

    def test_performance_large_palindrome(self):
        """测试大回文的性能"""
        solution = Solution()
        s = "a" * 1000
        expected = 0
        self.assertEqual(solution.minCut(s), expected)

    def test_performance_large_non_palindrome(self):
        """测试大非回文的性能"""
        solution = Solution()
        s = "abcdefghijklmnopqrstuvwxyz" * 40
        expected = len(s) - 1
        self.assertEqual(solution.minCut(s), expected)


if __name__ == "__main__":
    unittest.main()
