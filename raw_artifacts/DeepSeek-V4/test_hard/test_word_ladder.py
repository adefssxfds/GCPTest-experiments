import unittest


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


class TestWordLadder(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        solution = Solution()
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        expected = 5
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_example2(self):
        """测试示例2"""
        solution = Solution()
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log"]
        expected = 0
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_begin_word_equals_end_word(self):
        """测试开始词等于结束词"""
        solution = Solution()
        beginWord = "hit"
        endWord = "hit"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        expected = 1
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_direct_transformation(self):
        """测试直接变换"""
        solution = Solution()
        beginWord = "hit"
        endWord = "hot"
        wordList = ["hot"]
        expected = 2
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_no_transformation(self):
        """测试无法变换"""
        solution = Solution()
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog"]
        expected = 0
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_single_letter_words(self):
        """测试单字母单词"""
        solution = Solution()
        beginWord = "a"
        endWord = "c"
        wordList = ["a", "b", "c"]
        expected = 3  # a -> b -> c
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_longer_words(self):
        """测试更长单词"""
        solution = Solution()
        beginWord = "abc"
        endWord = "def"
        wordList = ["abc", "abd", "abe", "abf", "adf", "aef", "def"]
        expected = 5  # abc -> abd -> abf -> aef -> def (或其他路径)
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), 5)

    def test_multiple_paths(self):
        """测试多条路径"""
        solution = Solution()
        beginWord = "cat"
        endWord = "dog"
        wordList = ["cat", "bat", "bag", "bog", "dog"]
        expected = 5  # cat -> bat -> bag -> bog -> dog
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_empty_word_list(self):
        """测试空单词列表"""
        solution = Solution()
        beginWord = "hit"
        endWord = "cog"
        wordList = []
        expected = 0
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_begin_word_not_in_list(self):
        """测试开始词不在列表中"""
        solution = Solution()
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        expected = 5
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_all_words_same_length(self):
        """测试所有单词等长"""
        solution = Solution()
        beginWord = "aaaa"
        endWord = "bbbb"
        wordList = ["aaab", "aabb", "abbb", "bbbb"]
        expected = 5  # aaaa -> aaab -> aabb -> abbb -> bbbb
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_shortest_path_not_unique(self):
        """测试最短路径不唯一"""
        solution = Solution()
        beginWord = "lead"
        endWord = "gold"
        wordList = ["lead", "load", "goad", "gold", "lend", "gend"]
        expected = 4  # lead -> load -> goad -> gold
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_cycle_in_graph(self):
        """测试图中有环"""
        solution = Solution()
        beginWord = "hot"
        endWord = "dot"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        expected = 2
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_large_word_list(self):
        """测试大的单词列表"""
        solution = Solution()
        beginWord = "aaaa"
        endWord = "zzzz"
        # 创建一个大的单词列表（26个字母的组合）
        wordList = []
        for c1 in "abcdefghijklmnopqrstuvwxyz":
            for c2 in "abcdefghijklmnopqrstuvwxyz":
                wordList.append(c1 + c2 + "aa")
        # 这个列表可能很大，但不包含从aaaa到zzzz的路径
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList[:100]), 0)

    def test_all_possible_transformations(self):
        """测试所有可能的变换"""
        solution = Solution()
        beginWord = "abc"
        endWord = "abd"
        wordList = ["abc", "abd", "abe", "abf", "acd", "bcd"]
        expected = 2  # abc -> abd (直接)
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_words_with_duplicates(self):
        """测试重复单词（不应该有重复）"""
        solution = Solution()
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog", "cog"]
        expected = 5
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_one_letter_difference(self):
        """测试所有单词只差一个字母"""
        solution = Solution()
        beginWord = "a"
        endWord = "z"
        wordList = []
        for i in range(ord("a"), ord("z") + 1):
            wordList.append(chr(i))
        expected = 26  # a -> b -> c -> ... -> z
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_same_length_required(self):
        """测试所有单词等长（隐含要求）"""
        solution = Solution()
        beginWord = "abc"
        endWord = "def"
        wordList = ["abc", "abd", "abe", "def"]
        expected = 4  # abc -> abd -> abe -> def (如果abe->def只差一个字母)
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), 4)

    def test_performance_with_big_input(self):
        """测试大输入的性能"""
        solution = Solution()
        beginWord = "a" * 10
        endWord = "b" * 10
        wordList = []
        # 创建10个单词，每个与前一个只差一个字符
        for i in range(11):
            word = "a" * (10 - i) + "b" * i
            wordList.append(word)
        expected = 11  # aaaaaaaaaa -> aaaaaaaaab -> ... -> bbbbbbbbbb
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_no_possible_path_due_to_length_mismatch(self):
        """测试因长度不同而无法变换"""
        solution = Solution()
        beginWord = "abc"
        endWord = "defg"
        wordList = ["abc", "def", "defg"]
        expected = 0
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), expected)

    def test_multiple_intermediate_words(self):
        """测试多个中间词"""
        solution = Solution()
        beginWord = "plant"
        endWord = "plane"
        wordList = ["plant", "plank", "plans", "plane"]
        expected = 3  # plant -> plank -> plane (或plant -> plans -> plane)
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), 3)

    def test_alternative_paths(self):
        """测试替代路径"""
        solution = Solution()
        beginWord = "made"
        endWord = "maid"
        wordList = ["made", "madd", "mad", "maid"]
        expected = 3  # made -> madd -> maid (或直接)
        self.assertEqual(solution.ladderLength(beginWord, endWord, wordList), 3)


if __name__ == "__main__":
    unittest.main()
