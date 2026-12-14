import unittest
from collections import deque


# ================= 你的原始代码部分 =================
class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        d = {}
        for word in wordList:
            for i in range(len(word)):
                s = word[:i] + "_" + word[i + 1 :]
                if s in d:
                    d[s].append(word)
                else:
                    d[s] = [word]

        queue, visited = [], set()
        queue.append((beginWord, 1))
        while queue:
            word, steps = queue.pop(0)
            if word not in visited:
                visited.add(word)

                if word == endWord:
                    return steps
                else:
                    for index in range(len(word)):
                        s = word[:index] + "_" + word[index + 1 :]
                        neigh_words = []
                        if s in d:
                            neigh_words = d[s]

                        for neigh in neigh_words:
                            if neigh not in visited:
                                queue.append((neigh, steps + 1))
        return 0


# ================================================


# ================= 测试代码部分 =================
class TestWordLadder(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试题目中的示例 1"""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        expected = 5  # hit -> hot -> dot -> dog -> cog
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )

    def test_example_2(self):
        """测试题目中的示例 2 (无法到达终点)"""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log"]
        expected = 0
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )

    def test_begin_equals_end(self):
        """测试起点和终点相同的情况"""
        beginWord = "cat"
        endWord = "cat"
        wordList = ["cat", "dog"]
        expected = 1
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )

    def test_one_step_transformation(self):
        """测试一步即可到达终点的情况"""
        beginWord = "a"
        endWord = "b"
        wordList = ["b"]
        expected = 2  # a -> b
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )

    def test_end_word_not_in_list(self):
        """测试终点单词不在字典中的情况"""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["cot", "cog"]
        expected = 0
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )

    def test_multiple_paths(self):
        """测试存在多条路径，但应返回最短路径的情况"""
        beginWord = "cat"
        endWord = "dog"
        # 路径1: cat -> cot -> dog
        # 路径2: cat -> dat -> dog (假设 dat 在字典中)
        wordList = ["cot", "dog", "dat"]
        expected = 3
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )

    def test_empty_word_list(self):
        """测试空字典的情况"""
        beginWord = "hit"
        endWord = "cog"
        wordList = []
        expected = 0
        self.assertEqual(
            self.solution.ladderLength(beginWord, endWord, wordList), expected
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
