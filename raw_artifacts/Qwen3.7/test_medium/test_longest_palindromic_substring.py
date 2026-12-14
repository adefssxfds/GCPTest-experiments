import unittest


# ==================== 你提供的三种解法 ====================
def longest_palindrome(s: str) -> str:
    """中心扩展法"""
    if not s:
        return ""
    
    start = 0
    max_len = 1
    
    def expand_around_center(left: int, right: int) -> int:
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
    
    return s[start:start + max_len]


def longest_palindrome_dp(s: str) -> str:
    """动态规划法"""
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
    
    return s[start:start + max_len]


def longest_palindrome_manacher(s: str) -> str:
    """Manacher算法"""
    if not s:
        return ""
    processed = '#'.join('^{}$'.format(s))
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
    return s[start:start + max_len]


# ==================== 测试代码 ====================
class TestLongestPalindrome(unittest.TestCase):
    """最长回文子串 - 单元测试"""

    def setUp(self):
        self.solutions = [
            longest_palindrome,
            longest_palindrome_dp,
            longest_palindrome_manacher
        ]
        self.solution_names = ["中心扩展法", "动态规划法", "Manacher算法"]

    def _test_all_solutions(self, s, expected_length):
        """辅助方法：测试所有解法"""
        for solution, name in zip(self.solutions, self.solution_names):
            result = solution(s)
            self.assertEqual(len(result), expected_length,
                           f"{name}: s='{s}' 期望长度{expected_length}, 实际长度{len(result)}")
            # 验证结果确实是回文
            self.assertEqual(result, result[::-1],
                           f"{name}: s='{s}' 结果'{result}'不是回文")

    def test_example_1(self):
        """示例1: "babad" -> 长度3 ("bab"或"aba")"""
        self._test_all_solutions("babad", 3)

    def test_example_2(self):
        """示例2: "cbbd" -> 长度2 ("bb")"""
        self._test_all_solutions("cbbd", 2)

    def test_empty_string(self):
        """空字符串 -> 长度0"""
        for solution, name in zip(self.solutions, self.solution_names):
            self.assertEqual(solution(""), "")

    def test_single_char(self):
        """单字符 -> 长度1"""
        self._test_all_solutions("a", 1)

    def test_all_same_char(self):
        """全部相同字符"""
        self._test_all_solutions("aaaa", 4)

    def test_no_palindrome_longer_than_1(self):
        """没有长度>1的回文"""
        self._test_all_solutions("abc", 1)

    def test_even_length_palindrome(self):
        """偶数长度回文"""
        self._test_all_solutions("abba", 4)

    def test_odd_length_palindrome(self):
        """奇数长度回文"""
        self._test_all_solutions("racecar", 7)

    def test_palindrome_at_start(self):
        """回文在开头"""
        self._test_all_solutions("abacdef", 3)  # "aba"

    def test_palindrome_at_end(self):
        """回文在结尾"""
        self._test_all_solutions("abcdefed", 3)  # "efe"

    def test_multiple_palindromes_same_length(self):
        """多个等长回文"""
        self._test_all_solutions("abaxyzzyxf", 4)  # "xyzzyx" 的一部分

    def test_long_string(self):
        """长字符串"""
        self._test_all_solutions("a" * 1000, 1000)

    def test_mixed_case(self):
        """大小写混合（区分大小写）"""
        self._test_all_solutions("Aa", 1)

    def test_with_numbers(self):
        """包含数字"""
        self._test_all_solutions("12321abc", 5)  # "12321"

    def test_consistency(self):
        """验证三种解法结果长度一致"""
        test_cases = ["babad", "cbbd", "a", "ac", "bb", "abcba", "abccba", "racecar"]
        for s in test_cases:
            with self.subTest(s=s):
                lengths = [len(sol(s)) for sol in self.solutions]
                self.assertEqual(len(set(lengths)), 1, f"三种解法对'{s}'结果长度不一致")


if __name__ == "__main__":
    unittest.main(verbosity=2)