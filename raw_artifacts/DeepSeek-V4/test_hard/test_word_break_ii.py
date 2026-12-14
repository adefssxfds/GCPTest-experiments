import unittest


class Solution(object):
    def wordBreak(self, s, wordDict):
        self.result = []
        self.dfs(s, wordDict, "")
        return self.result

    def dfs(self, s, wordDict, currStr):
        if self.check(s, wordDict):
            if len(s) == 0:
                self.result.append(currStr[1:])
            for i in range(1, len(s) + 1):
                if s[:i] in wordDict:
                    self.dfs(s[i:], wordDict, currStr + " " + s[:i])

    def check(self, s, wordDict):
        dp = [False for _ in range(len(s) + 1)]
        dp[0] = True

        for i in range(len(s)):
            for j in range(i, -1, -1):
                if dp[j] and s[j : i + 1] in wordDict:
                    dp[i + 1] = True
                    break

        return dp[len(s)]


class TestWordBreakII(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        solution = Solution()
        s = "catsanddog"
        wordDict = ["cat", "cats", "and", "sand", "dog"]
        expected = ["cats and dog", "cat sand dog"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example2(self):
        """测试示例2"""
        solution = Solution()
        s = "pineapplepenapple"
        wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
        expected = [
            "pine apple pen apple",
            "pineapple pen apple",
            "pine applepen apple",
        ]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example3(self):
        """测试示例3"""
        solution = Solution()
        s = "catsandog"
        wordDict = ["cats", "dog", "sand", "and", "cat"]
        expected = []
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_single_character(self):
        """测试单字符"""
        solution = Solution()
        s = "a"
        wordDict = ["a"]
        expected = ["a"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_single_character_not_found(self):
        """测试单字符未找到"""
        solution = Solution()
        s = "a"
        wordDict = ["b"]
        expected = []
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_repeated_words(self):
        """测试重复单词"""
        solution = Solution()
        s = "aaaa"
        wordDict = ["a", "aa"]
        expected = ["a a a a", "a a aa", "a aa a", "aa a a", "aa aa"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_multiple_combinations(self):
        """测试多种组合"""
        solution = Solution()
        s = "abc"
        wordDict = ["a", "b", "c", "ab", "bc"]
        expected = ["a b c", "a bc", "ab c"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_long_word(self):
        """测试长单词"""
        solution = Solution()
        s = "abcdef"
        wordDict = ["abc", "def", "abcdef"]
        expected = ["abcdef", "abc def"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_no_space_combinations(self):
        """测试不能分割的情况"""
        solution = Solution()
        s = "abcd"
        wordDict = ["ab", "cd", "abc", "d"]
        expected = ["abc d", "ab cd"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_overlapping_words(self):
        """测试重叠单词"""
        solution = Solution()
        s = "aaaaa"
        wordDict = ["a", "aa", "aaa"]
        # 存在多种组合方式
        result = solution.wordBreak(s, wordDict)
        self.assertTrue(len(result) > 0)

    def test_same_word_repeated(self):
        """测试重复使用同一个单词"""
        solution = Solution()
        s = "ababab"
        wordDict = ["ab"]
        expected = ["ab ab ab"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_empty_worddict(self):
        """测试空字典"""
        solution = Solution()
        s = "abc"
        wordDict = []
        expected = []
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_one_character_words(self):
        """测试单字符单词"""
        solution = Solution()
        s = "abc"
        wordDict = ["a", "b", "c"]
        expected = ["a b c"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_words_of_various_lengths(self):
        """测试不同长度的单词"""
        solution = Solution()
        s = "abcs"
        wordDict = ["a", "b", "c", "s", "ab", "bc", "cs", "abc"]
        expected = ["a b c s", "a b cs", "a bc s", "ab c s", "abc s"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_all_possible_combinations(self):
        """测试所有可能的组合"""
        solution = Solution()
        s = "abcd"
        wordDict = ["a", "b", "c", "d", "ab", "bc", "cd", "abc", "bcd"]
        expected = ["a b c d", "a b cd", "a bc d", "ab c d", "abc d"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_no_valid_segmentation(self):
        """测试没有有效分割"""
        solution = Solution()
        s = "abc"
        wordDict = ["ab", "bc", "ac"]
        expected = []
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_duplicate_words_not_allowed(self):
        """测试不允许重复单词"""
        solution = Solution()
        s = "abc"
        wordDict = ["a", "b", "c"]
        # 字典中的单词是唯一的，但可以重复使用
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, ["a b c"])

    def test_case_sensitivity(self):
        """测试大小写敏感性"""
        solution = Solution()
        s = "ABC"
        wordDict = ["ABC"]
        expected = ["ABC"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

        # 小写不应该匹配大写
        s = "abc"
        wordDict = ["ABC"]
        expected = []
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_max_length_string(self):
        """测试最大长度字符串（20个字符）"""
        solution = Solution()
        s = "a" * 20
        wordDict = ["a", "aa", "aaa", "aaaa"]
        result = solution.wordBreak(s, wordDict)
        # 应该有很多种组合方式
        self.assertTrue(len(result) > 0)
        # 检查所有结果的长度
        for sentence in result:
            words = sentence.split()
            reconstructed = "".join(words)
            self.assertEqual(reconstructed, s)

    def test_word_length_boundary(self):
        """测试单词长度边界"""
        solution = Solution()
        # 单词长度最大为10
        s = "a" * 20
        wordDict = ["a" * 10, "a" * 5, "a"]
        result = solution.wordBreak(s, wordDict)
        self.assertTrue(len(result) > 0)

    def test_complex_string(self):
        """测试复杂字符串"""
        solution = Solution()
        s = "leetcode"
        wordDict = ["leet", "code", "le", "et", "co", "de"]
        expected = ["leet code", "le et co de"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(sorted(result), sorted(expected))

    def test_unsorted_input(self):
        """测试未排序的输入"""
        solution = Solution()
        s = "helloworld"
        wordDict = ["hello", "world", "hell", "ow", "or", "ld"]
        expected = ["hello world"]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(result, expected)

    def test_long_sentence(self):
        """测试长句子"""
        solution = Solution()
        s = "abcdefghijklmnopqrst"
        wordDict = [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k",
            "l",
            "m",
            "n",
            "o",
            "p",
            "q",
            "r",
            "s",
            "t",
        ]
        result = solution.wordBreak(s, wordDict)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], "a b c d e f g h i j k l m n o p q r s t")

    def test_performance_with_many_words(self):
        """测试大量单词的性能"""
        solution = Solution()
        s = "abcdef"
        wordDict = [
            "a",
            "ab",
            "abc",
            "abcd",
            "abcde",
            "abcdef",
            "b",
            "bc",
            "bcd",
            "bcde",
            "bcdef",
            "c",
            "cd",
            "cde",
            "cdef",
            "d",
            "de",
            "def",
            "e",
            "ef",
            "f",
        ]
        result = solution.wordBreak(s, wordDict)
        # 应该有很多种组合
        self.assertTrue(len(result) > 0)

    def test_answer_limit(self):
        """测试答案不超过10^5的限制"""
        solution = Solution()
        # 创建一个会产生很多组合的字符串
        s = "aaaaaaa"
        wordDict = ["a", "aa"]
        result = solution.wordBreak(s, wordDict)
        # 答案数量应该是斐波那契数列的某种组合
        self.assertTrue(len(result) <= 100000)


if __name__ == "__main__":
    unittest.main()
