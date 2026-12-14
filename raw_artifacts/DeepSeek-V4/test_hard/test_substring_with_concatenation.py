import unittest
from collections import Counter


class Solution(object):
    def findSubstring(self, s, words):
        if not s or not words:
            return []

        counts = {}
        for word in words:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1

        result = []
        n, numOfWords, fixLen = len(s), len(words), len(words[0])

        for index in range(0, n - numOfWords * fixLen + 1):
            seen = {}

            index_j = 0
            while index_j < numOfWords:
                word = s[index + index_j * fixLen : index + (index_j + 1) * fixLen]
                if word in counts:
                    if word in seen:
                        seen[word] += 1
                    else:
                        seen[word] = 1

                    if seen[word] > counts[word]:
                        break
                else:
                    break
                index_j += 1

            if index_j == numOfWords:
                result.append(index)

        return result


class TestSubstringWithConcatenation(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        solution = Solution()
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        expected = [0, 9]
        result = solution.findSubstring(s, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example2(self):
        """测试示例2"""
        solution = Solution()
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "word"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_example3(self):
        """测试示例3"""
        solution = Solution()
        s = "barfoofoobarthefoobarman"
        words = ["bar", "foo", "the"]
        expected = [6, 9, 12]
        result = solution.findSubstring(s, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_single_word(self):
        """测试单个单词"""
        solution = Solution()
        s = "foobar"
        words = ["foo"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_single_word_not_found(self):
        """测试单个单词未找到"""
        solution = Solution()
        s = "foobar"
        words = ["baz"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_multiple_occurrences(self):
        """测试多次出现"""
        solution = Solution()
        s = "aaaaaa"
        words = ["a", "a"]
        expected = [0, 1, 2, 3, 4]
        result = solution.findSubstring(s, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_empty_string(self):
        """测试空字符串"""
        solution = Solution()
        s = ""
        words = ["foo", "bar"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_empty_words(self):
        """测试空单词列表"""
        solution = Solution()
        s = "foobar"
        words = []
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_words_with_duplicates(self):
        """测试包含重复单词"""
        solution = Solution()
        s = "barbar"
        words = ["bar", "bar"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_words_with_duplicates_not_found(self):
        """测试包含重复单词但未找到"""
        solution = Solution()
        s = "barfoo"
        words = ["bar", "bar"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_overlapping_patterns(self):
        """测试重叠模式"""
        solution = Solution()
        s = "abcabcabc"
        words = ["abc", "abc"]
        expected = [0, 3]
        result = solution.findSubstring(s, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_different_length_words(self):
        """测试不同长度单词"""
        solution = Solution()
        s = "ababab"
        words = ["ab", "ab", "ab"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_complex_pattern(self):
        """测试复杂模式"""
        solution = Solution()
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "good"]
        expected = [8]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_no_valid_substrings(self):
        """测试没有有效子串"""
        solution = Solution()
        s = "abcdefg"
        words = ["ab", "cd", "ef"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_overlapping_at_start(self):
        """测试在开头重叠"""
        solution = Solution()
        s = "abababab"
        words = ["ab", "ab"]
        expected = [0, 2, 4]
        result = solution.findSubstring(s, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_words_with_same_prefix(self):
        """测试相同前缀的单词"""
        solution = Solution()
        s = "foobarfoo"
        words = ["foo", "bar", "foo"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_long_string(self):
        """测试长字符串"""
        solution = Solution()
        s = "a" * 10000
        words = ["a", "a", "a"]
        expected = list(range(9998))
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected[:100])  # 只检查前100个，避免结果太大

    def test_many_words(self):
        """测试大量单词"""
        solution = Solution()
        words = ["a"] * 5000
        s = "a" * 15000
        expected = list(range(10001))
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected[:100])  # 只检查前100个

    def test_case_sensitivity(self):
        """测试大小写敏感性"""
        solution = Solution()
        s = "FooBar"
        words = ["foo", "bar"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_all_positions(self):
        """测试所有位置"""
        solution = Solution()
        s = "ababab"
        words = ["ab"]
        expected = [0, 2, 4]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_single_character_words(self):
        """测试单字符单词"""
        solution = Solution()
        s = "abcabc"
        words = ["a", "b", "c"]
        expected = [0, 3]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_words_of_different_lengths(self):
        """测试不同长度的单词"""
        solution = Solution()
        s = "abcde"
        words = ["ab", "cd", "e"]
        expected = []  # 所有单词必须等长
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_duplicate_words(self):
        """测试重复单词"""
        solution = Solution()
        s = "aaaaaa"
        words = ["aa", "aa", "aa"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_non_overlapping_words(self):
        """测试不重叠单词"""
        solution = Solution()
        s = "abxcdxef"
        words = ["ab", "cd", "ef"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_partial_match(self):
        """测试部分匹配"""
        solution = Solution()
        s = "barfoobaz"
        words = ["foo", "bar"]
        expected = [0]
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)

    def test_whitespace_not_allowed(self):
        """测试不允许空白字符"""
        solution = Solution()
        s = "a b c"
        words = ["a", "b", "c"]
        expected = []
        result = solution.findSubstring(s, words)
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
