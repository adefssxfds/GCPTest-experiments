import unittest


# 这里复制您提供的三种实现
def longest_palindrome(s: str) -> str:
    if not s:
        return ""

    start = 0
    max_len = 1

    def expand_around_center(left: int, right: int) -> int:
        """Expand around center and return length of palindrome."""
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1

    for i in range(len(s)):
        len1 = expand_around_center(i, i)
        len2 = expand_around_center(i, i + 1)
        current_max = max(len1, len2)

        if current_max > max_len:
            max_len = current_max
            start = i - (current_max - 1) // 2

    return s[start : start + max_len]


def longest_palindrome_dp(s: str) -> str:
    if not s:
        return ""

    n = len(s)
    dp = [[False] * n for _ in range(n)]

    start = 0
    max_len = 1

    for i in range(n):
        dp[i][i] = True
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            start = i
            max_len = 2
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                if length > max_len:
                    start = i
                    max_len = length

    return s[start : start + max_len]


def longest_palindrome_manacher(s: str) -> str:
    if not s:
        return ""
    processed = "#".join("^{}$".format(s))
    n = len(processed)
    P = [0] * n
    center = right = 0

    for i in range(1, n - 1):
        mirror = 2 * center - i

        if i < right:
            P[i] = min(right - i, P[mirror])
        try:
            while processed[i + P[i] + 1] == processed[i - P[i] - 1]:
                P[i] += 1
        except IndexError:
            pass
        if i + P[i] > right:
            center, right = i, i + P[i]
    max_len = max(P)
    center_index = P.index(max_len)
    start = (center_index - max_len) // 2
    return s[start : start + max_len]


class TestLongestPalindrome(unittest.TestCase):
    """测试最长回文子串功能"""

    def test_example_1(self):
        """测试示例1: s = "babad" -> "bab" 或 "aba" """
        s = "babad"
        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        # 三种实现应该返回相同长度
        self.assertEqual(len(result1), len(result2))
        self.assertEqual(len(result1), len(result3))

        # 结果应该是回文
        self.assertTrue(result1 == result1[::-1])
        self.assertTrue(result2 == result2[::-1])
        self.assertTrue(result3 == result3[::-1])

        # 结果应该是 "bab" 或 "aba"
        self.assertIn(result1, ["bab", "aba"])
        self.assertIn(result2, ["bab", "aba"])
        self.assertIn(result3, ["bab", "aba"])

    def test_example_2(self):
        """测试示例2: s = "cbbd" -> "bb" """
        s = "cbbd"

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, "bb")
        self.assertEqual(result2, "bb")
        self.assertEqual(result3, "bb")

    def test_single_character(self):
        """测试单个字符"""
        test_cases = ["a", "b", "c", "1", "A", "z"]

        for s in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, s)
                self.assertEqual(result2, s)
                self.assertEqual(result3, s)

    def test_empty_string(self):
        """测试空字符串"""
        s = ""

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, "")
        self.assertEqual(result2, "")
        self.assertEqual(result3, "")

    def test_all_same_characters(self):
        """测试所有字符相同"""
        test_cases = [
            ("aa", "aa"),
            ("aaa", "aaa"),
            ("aaaa", "aaaa"),
            ("aaaaa", "aaaaa"),
            ("bb", "bb"),
            ("bbb", "bbb"),
            ("cccc", "cccc"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_even_length_palindromes(self):
        """测试偶数长度回文"""
        test_cases = [
            ("aa", "aa"),
            ("abba", "abba"),
            ("abcba", "abcba"),
            ("aabbaa", "aabbaa"),
            ("abccba", "abccba"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_odd_length_palindromes(self):
        """测试奇数长度回文"""
        test_cases = [
            ("a", "a"),
            ("aba", "aba"),
            ("abcba", "abcba"),
            ("abacaba", "abacaba"),
            ("abcdcba", "abcdcba"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_multiple_palindromes(self):
        """测试多个回文，返回第一个最长"""
        test_cases = [
            ("babad", ["bab", "aba"]),
            ("cbbd", ["bb"]),
            ("abcda", ["a"]),
            ("abacdfgdcaba", ["aba", "aca"]),  # 有多个回文
            ("aab", ["aa"]),
            ("abb", ["bb"]),
        ]

        for s, expected_options in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                # 检查结果是否在期望的选项中
                self.assertIn(result1, expected_options)
                self.assertIn(result2, expected_options)
                self.assertIn(result3, expected_options)

    def test_mixed_characters(self):
        """测试混合字符"""
        test_cases = [
            ("a1b1a", "a1b1a"),
            ("a1b2b1a", "a1b2b1a"),
            ("abc12321cba", "abc12321cba"),
            ("A1B2C2B1A", "A1B2C2B1A"),
            ("abCba", "abCba"),
            ("aBcBa", "aBcBa"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_long_string(self):
        """测试长字符串（最大长度1000）"""
        # 创建长度为1000的回文
        base = "a" * 499
        s = base + "b" + base
        self.assertEqual(len(s), 999)

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(len(result1), 999)
        self.assertEqual(len(result2), 999)
        self.assertEqual(len(result3), 999)
        self.assertTrue(result1 == result1[::-1])
        self.assertTrue(result2 == result2[::-1])
        self.assertTrue(result3 == result3[::-1])

    def test_nested_palindromes(self):
        """测试嵌套回文"""
        test_cases = [
            ("abacaba", "abacaba"),
            ("abcba", "abcba"),
            ("abccba", "abccba"),
            ("aabbaa", "aabbaa"),
            ("abcdeedcba", "abcdeedcba"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_no_palindrome_longer_than_1(self):
        """测试没有长度大于1的回文"""
        test_cases = [
            ("ab", "a"),
            ("abc", "a"),
            ("abcd", "a"),
            ("abcdef", "a"),
            ("123456", "1"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                # 应该是长度为1的回文
                self.assertEqual(len(result1), 1)
                self.assertEqual(len(result2), 1)
                self.assertEqual(len(result3), 1)

                # 结果应该在字符串中
                self.assertIn(result1, s)
                self.assertIn(result2, s)
                self.assertIn(result3, s)

    def test_all_implementations_consistent(self):
        """测试三种实现的一致性"""
        import random
        import string

        test_cases = [
            "babad",
            "cbbd",
            "a",
            "",
            "aa",
            "aaa",
            "abba",
            "abcba",
            "aabbaa",
            "abacaba",
            "12321",
            "A1B2C2B1A",
            "abcdefghijklmnopqrstuvwxyz",
            "a" * 100,
            "a" * 50 + "b" + "a" * 50,
        ]

        # 生成随机测试用例
        for _ in range(20):
            length = random.randint(0, 30)
            s = "".join(
                random.choice(string.ascii_letters + string.digits)
                for _ in range(length)
            )
            test_cases.append(s)

        for s in test_cases:
            with self.subTest(s=s[:20] + "..." if len(s) > 20 else s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                # 所有实现应该返回相同长度
                self.assertEqual(len(result1), len(result2))
                self.assertEqual(len(result1), len(result3))

                # 所有结果应该是回文
                if result1:
                    self.assertTrue(result1 == result1[::-1])
                if result2:
                    self.assertTrue(result2 == result2[::-1])
                if result3:
                    self.assertTrue(result3 == result3[::-1])

                # 结果应该都在原字符串中
                self.assertIn(result1, s)
                self.assertIn(result2, s)
                self.assertIn(result3, s)

    def test_case_sensitivity(self):
        """测试大小写敏感性"""
        test_cases = [
            ("Aa", "A"),
            ("AaA", "AaA"),
            ("AaAa", "AaA"),
            ("aBa", "aBa"),
            ("AbA", "AbA"),
            ("AbBa", "AbBa"),
            ("aBbA", "aBbA"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_digit_strings(self):
        """测试数字字符串"""
        test_cases = [
            ("12321", "12321"),
            ("123321", "123321"),
            ("1234321", "1234321"),
            ("123454321", "123454321"),
            ("12345654321", "12345654321"),
            ("123456", "1"),  # 没有回文>1
            ("1234567", "1"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)


class TestLongestPalindromeEdgeCases(unittest.TestCase):
    """测试边界情况"""

    def test_minimum_length(self):
        """测试最小长度（1）"""
        s = "a"

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, "a")
        self.assertEqual(result2, "a")
        self.assertEqual(result3, "a")

    def test_maximum_length(self):
        """测试最大长度（1000）"""
        # 创建长度为1000的回文
        base = "a" * 500
        s = base + "b" + base[::-1]
        self.assertEqual(len(s), 1001)  # 稍微超过1000

        # 使用500+499+500 = 1499? 调整
        base = "a" * 499
        s = base + "b" + base
        self.assertEqual(len(s), 999)

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(len(result1), 999)
        self.assertEqual(len(result2), 999)
        self.assertEqual(len(result3), 999)

    def test_all_same_characters_long(self):
        """测试所有相同字符的长字符串"""
        s = "a" * 100

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, s)
        self.assertEqual(result2, s)
        self.assertEqual(result3, s)

    def test_alternating_characters(self):
        """测试交替字符"""
        test_cases = [
            ("ababababa", "ababababa"),  # 9个字符，全部回文
            ("abababab", "abababa"),  # 8个字符
            ("abababa", "abababa"),
            ("ababab", "ababa"),
            ("ababa", "ababa"),
            ("abab", "aba"),
        ]

        for s, expected in test_cases:
            with self.subTest(s=s):
                result1 = longest_palindrome(s)
                result2 = longest_palindrome_dp(s)
                result3 = longest_palindrome_manacher(s)

                self.assertEqual(result1, expected)
                self.assertEqual(result2, expected)
                self.assertEqual(result3, expected)

    def test_palindrome_at_beginning(self):
        """测试回文在开头"""
        s = "abacdef"
        expected = "aba"

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_palindrome_at_end(self):
        """测试回文在结尾"""
        s = "defabac"
        expected = "aba"

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_palindrome_in_middle(self):
        """测试回文在中间"""
        s = "xyzabacbaabc"
        expected = "abcba"

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_multiple_longest(self):
        """测试多个最长回文"""
        s = "abac"
        # "aba" 是回文，长度为3

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(len(result1), 3)
        self.assertEqual(len(result2), 3)
        self.assertEqual(len(result3), 3)

        # 应该是 "aba"
        self.assertEqual(result1, "aba")
        self.assertEqual(result2, "aba")
        self.assertEqual(result3, "aba")


class TestLongestPalindromePerformance(unittest.TestCase):
    """性能测试"""

    def test_center_expansion_performance(self):
        """测试中心扩展法的性能"""
        import time

        # 创建长字符串
        s = "a" * 500 + "b" + "a" * 500

        start = time.time()
        result = longest_palindrome(s)
        elapsed = time.time() - start

        self.assertEqual(len(result), 1001)
        self.assertLess(elapsed, 0.1)  # 应该在0.1秒内完成

    def test_dp_performance(self):
        """测试动态规划法的性能"""
        import time

        s = "a" * 500 + "b" + "a" * 500

        start = time.time()
        result = longest_palindrome_dp(s)
        elapsed = time.time() - start

        self.assertEqual(len(result), 1001)
        self.assertLess(elapsed, 0.5)  # DP方法可能稍慢

    def test_manacher_performance(self):
        """测试Manacher算法的性能"""
        import time

        s = "a" * 500 + "b" + "a" * 500

        start = time.time()
        result = longest_palindrome_manacher(s)
        elapsed = time.time() - start

        self.assertEqual(len(result), 1001)
        self.assertLess(elapsed, 0.1)  # Manacher算法很快

    def test_performance_comparison(self):
        """比较三种方法的性能"""
        import time

        s = "a" * 200 + "b" * 200 + "a" * 200

        # 测试中心扩展法
        start = time.time()
        longest_palindrome(s)
        center_time = time.time() - start

        # 测试动态规划
        start = time.time()
        longest_palindrome_dp(s)
        dp_time = time.time() - start

        # 测试Manacher算法
        start = time.time()
        longest_palindrome_manacher(s)
        manacher_time = time.time() - start

        # 打印性能结果
        print(f"Center expansion time: {center_time:.6f}s")
        print(f"DP time: {dp_time:.6f}s")
        print(f"Manacher time: {manacher_time:.6f}s")

        # 所有方法都应该在合理时间内完成
        self.assertLess(center_time, 0.5)
        self.assertLess(dp_time, 0.5)
        self.assertLess(manacher_time, 0.5)

    def test_worst_case_performance(self):
        """测试最坏情况下的性能"""
        import time

        # 最坏情况：所有字符相同，三种方法都会高效处理
        s = "a" * 1000

        # 测试中心扩展法
        start = time.time()
        result1 = longest_palindrome(s)
        center_time = time.time() - start

        # 测试动态规划
        start = time.time()
        result2 = longest_palindrome_dp(s)
        dp_time = time.time() - start

        # 测试Manacher算法
        start = time.time()
        result3 = longest_palindrome_manacher(s)
        manacher_time = time.time() - start

        self.assertEqual(result1, s)
        self.assertEqual(result2, s)
        self.assertEqual(result3, s)

        # 所有方法都应该很快
        self.assertLess(center_time, 0.01)
        self.assertLess(manacher_time, 0.01)
        # DP方法可能稍慢，但应该也能在合理时间内完成
        self.assertLess(dp_time, 0.5)


class TestLongestPalindromeComprehensive(unittest.TestCase):
    """综合测试"""

    def test_all_palindromes_length_4(self):
        """测试所有长度为4的回文"""
        import itertools

        chars = "abc123"
        for combo in itertools.product(chars, repeat=4):
            s = "".join(combo)
            # 找出所有回文子串并验证最长回文算法
            expected = ""
            for i in range(len(s)):
                for j in range(i, len(s)):
                    substr = s[i : j + 1]
                    if substr == substr[::-1] and len(substr) > len(expected):
                        expected = substr

            result1 = longest_palindrome(s)
            result2 = longest_palindrome_dp(s)
            result3 = longest_palindrome_manacher(s)

            self.assertEqual(result1, expected)
            self.assertEqual(result2, expected)
            self.assertEqual(result3, expected)

    def test_random_strings(self):
        """测试随机字符串"""
        import random
        import string

        for _ in range(30):
            length = random.randint(0, 20)
            s = "".join(
                random.choice(string.ascii_lowercase + string.digits)
                for _ in range(length)
            )

            # 暴力验证所有回文子串
            expected = ""
            for i in range(len(s)):
                for j in range(i, len(s)):
                    substr = s[i : j + 1]
                    if substr == substr[::-1] and len(substr) > len(expected):
                        expected = substr

            result1 = longest_palindrome(s)
            result2 = longest_palindrome_dp(s)
            result3 = longest_palindrome_manacher(s)

            self.assertEqual(result1, expected)
            self.assertEqual(result2, expected)
            self.assertEqual(result3, expected)

    def test_palindrome_property(self):
        """测试回文性质"""
        # 对于任何字符串，最长回文子串本身必须是回文
        import random
        import string

        for _ in range(30):
            s = "".join(
                random.choice(string.ascii_lowercase)
                for _ in range(random.randint(1, 30))
            )

            result1 = longest_palindrome(s)
            result2 = longest_palindrome_dp(s)
            result3 = longest_palindrome_manacher(s)

            # 结果必须是回文
            self.assertTrue(result1 == result1[::-1])
            self.assertTrue(result2 == result2[::-1])
            self.assertTrue(result3 == result3[::-1])

            # 结果必须是原字符串的子串
            self.assertIn(result1, s)
            self.assertIn(result2, s)
            self.assertIn(result3, s)

    def test_string_with_all_characters(self):
        """测试包含所有字符类型的字符串"""
        import string

        s = string.ascii_letters + string.digits
        # 这个字符串应该没有很长的回文

        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)

        self.assertEqual(len(result1), 1)
        self.assertEqual(len(result2), 1)
        self.assertEqual(len(result3), 1)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
