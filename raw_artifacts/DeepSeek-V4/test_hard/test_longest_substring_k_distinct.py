import unittest


class Solution(object):
    def lengthOfLongestSubstringKDistinct(self, S, K):
        charMapping, start = {}, 0
        result = 0
        for end, s in enumerate(S):
            if s in charMapping:
                charMapping[s] += 1
            else:
                charMapping[s] = 1

            if len(charMapping) <= K:
                result = max(result, end - start + 1)
            else:
                while len(charMapping) > K:
                    character = S[start]
                    freq = charMapping[character]
                    if freq == 1:
                        del charMapping[character]
                    else:
                        charMapping[character] -= 1
                    start += 1
        return result


class TestLongestSubstringKDistinct(unittest.TestCase):
    def test_example_from_prompt(self):
        """测试题目中的示例"""
        solution = Solution()
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("abcadcacacaca", 3), 11
        )
        # 解释：最长的包含3个不同字符的子串是"cadcacacaca"，长度为11

    def test_empty_string(self):
        """测试空字符串"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("", 2), 0)

    def test_k_zero(self):
        """测试K=0的情况"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("abc", 0), 0)

    def test_single_character(self):
        """测试单字符字符串"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("a", 1), 1)
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("a", 2), 1)

    def test_all_same_characters(self):
        """测试所有字符相同"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("aaaaa", 1), 5)
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("aaaaa", 2), 5)

    def test_k_equals_distinct_count(self):
        """测试K等于不同字符数量"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("abcabcabc", 3), 9)
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("aabbcc", 2), 6)

    def test_k_less_than_distinct_count(self):
        """测试K小于不同字符数量"""
        solution = Solution()
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("abcabcabc", 2), 4
        )  # "abca" 或 "bcab"
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("aabbcc", 1), 2
        )  # "aa" 或 "bb" 或 "cc"

    def test_k_greater_than_distinct_count(self):
        """测试K大于不同字符数量"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("abc", 5), 3)
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("aabb", 3), 4)

    def test_mixed_characters(self):
        """测试混合字符"""
        solution = Solution()
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("abaccc", 2), 4
        )  # "accc" 或 "bacc"
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("ababac", 2), 6
        )  # 整个字符串只有a和b

    def test_long_string_with_limited_distinct(self):
        """测试包含有限不同字符的长字符串"""
        solution = Solution()
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct(
                "a" * 100 + "b" * 100 + "c" * 100, 2
            ),
            200,
        )
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct(
                "a" * 100 + "b" * 100 + "c" * 100, 1
            ),
            100,
        )

    def test_repeated_pattern(self):
        """测试重复模式"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("abababab", 2), 8)
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("abcabcabcabc", 2), 4
        )  # "abca" 或 "bcab"

    def test_unicode_characters(self):
        """测试Unicode字符"""
        solution = Solution()
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("你好世界你好", 2), 4
        )  # "你好世界" 或 "世界你好"
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct("你好你好你好", 1), 6
        )  # 只有"你"和"好"

    def test_edge_case_k_negative(self):
        """测试K为负数（虽然不预期，但确保不会崩溃）"""
        solution = Solution()
        self.assertEqual(solution.lengthOfLongestSubstringKDistinct("abc", -1), 0)

    def test_performance_large_input(self):
        """测试大输入的性能"""
        solution = Solution()
        # 创建包含10000个字符的字符串，其中只有5个不同字符
        chars = ["a", "b", "c", "d", "e"]
        s = "".join(chars[i % 5] for i in range(10000))
        self.assertEqual(
            solution.lengthOfLongestSubstringKDistinct(s, 3), 6000
        )  # 每5个字符中连续的3个不同字符

    def test_sliding_window_correctness(self):
        """测试滑动窗口算法的正确性"""
        solution = Solution()
        test_cases = [
            ("eceba", 2, 3),  # "ece"
            ("aa", 1, 2),  # "aa"
            ("ab", 1, 1),  # "a" 或 "b"
            ("abc", 2, 2),  # "ab" 或 "bc"
            ("abac", 2, 3),  # "aba" 或 "bac"
            ("abac", 3, 4),  # "abac"
        ]
        for s, k, expected in test_cases:
            with self.subTest(s=s, k=k):
                self.assertEqual(
                    solution.lengthOfLongestSubstringKDistinct(s, k), expected
                )


if __name__ == "__main__":
    unittest.main()
