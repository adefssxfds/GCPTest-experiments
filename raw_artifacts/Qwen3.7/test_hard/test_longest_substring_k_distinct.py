import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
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


class TestLengthOfLongestSubstringKDistinct(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_basic_example(self):
        """基础测试: "abcadcacacaca", K=3"""
        S = "abcadcacacaca"
        K = 3
        # 最长子串可以是 "cadcacacaca" (包含 a, c, d)，长度为 11
        expected = 11
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )

    def test_k_equals_2(self):
        """基础测试: K=2"""
        S = "eceba"
        K = 2
        # 最长子串为 "ece"，长度为 3
        expected = 3
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )

    def test_k_equals_1(self):
        """基础测试: K=1 (寻找最长连续相同字符)"""
        S = "aaabbbcccc"
        K = 1
        expected = 4  # "cccc"
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )

    def test_empty_string(self):
        """边界测试: 空字符串"""
        S = ""
        K = 2
        expected = 0
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )

    def test_k_is_zero(self):
        """边界测试: K=0 (不允许包含任何字符)"""
        S = "abc"
        K = 0
        expected = 0
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )

    def test_k_larger_than_string(self):
        """边界测试: K 大于字符串中不同字符的总数"""
        S = "abcdef"
        K = 10
        expected = 6  # 整个字符串都符合条件
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )

    def test_all_same_characters(self):
        """测试: 字符串中所有字符都相同"""
        S = "aaaaaaa"
        K = 1
        expected = 7
        self.assertEqual(
            self.solution.lengthOfLongestSubstringKDistinct(S, K), expected
        )


if __name__ == "__main__":
    unittest.main()
