import unittest


# ================= 你的原始代码部分 =================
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


# ================================================


# ================= 测试代码部分 =================
class TestWordBreakII(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试题目中的示例 1"""
        s = "catsanddog"
        wordDict = ["cat", "cats", "and", "sand", "dog"]
        expected = ["cats and dog", "cat sand dog"]
        self.assertEqual(sorted(self.solution.wordBreak(s, wordDict)), sorted(expected))

    def test_example_2(self):
        """测试题目中的示例 2 (包含重叠单词的情况)"""
        s = "pineapplepenapple"
        wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
        expected = [
            "pine apple pen apple",
            "pineapple pen apple",
            "pine applepen apple",
        ]
        self.assertEqual(sorted(self.solution.wordBreak(s, wordDict)), sorted(expected))

    def test_example_3(self):
        """测试题目中的示例 3 (无法拆分的情况)"""
        s = "catsandog"
        wordDict = ["cats", "dog", "sand", "and", "cat"]
        expected = []
        self.assertEqual(self.solution.wordBreak(s, wordDict), expected)

    def test_single_word(self):
        """测试字符串本身就是一个字典单词"""
        s = "apple"
        wordDict = ["apple"]
        expected = ["apple"]
        self.assertEqual(self.solution.wordBreak(s, wordDict), expected)

    def test_reuse_word(self):
        """测试同一个单词被多次使用的情况"""
        s = "aaaa"
        wordDict = ["a", "aa"]
        expected = ["a a a a", "aa a a", "a aa a", "a a aa", "aa aa"]
        self.assertEqual(sorted(self.solution.wordBreak(s, wordDict)), sorted(expected))

    def test_no_valid_segmentation(self):
        """测试字典中完全没有能匹配上的单词"""
        s = "abcdef"
        wordDict = ["xyz", "uvw"]
        expected = []
        self.assertEqual(self.solution.wordBreak(s, wordDict), expected)

    def test_pruning_logic(self):
        """
        测试 DFS 剪枝逻辑：
        前半段能匹配，但后半段无论如何都拼不出来，
        此时 check() 应该返回 False，阻止无效搜索。
        """
        s = "catsand"
        wordDict = ["cats", "cat", "sand", "dog"]
        # "cats" 匹配后剩下 "and"，但字典里没有 "and"，所以无法继续
        expected = []
        self.assertEqual(self.solution.wordBreak(s, wordDict), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
