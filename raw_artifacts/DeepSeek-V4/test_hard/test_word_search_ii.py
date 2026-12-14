import unittest


class TrieNode(object):
    def __init__(self):
        self.value, self.links = None, [None] * 26


class Trie(object):
    def __init__(self):
        self.root = TrieNode()
        return

    def insert(self, word):
        if word:
            curr = self.root
            for ch in word:
                offset = ord(ch) - ord("a")
                if curr.links[offset] == None:
                    curr.links[offset] = TrieNode()
                curr = curr.links[offset]
            curr.value = word
        return


class Solution(object):
    def helper(self, x, y, board, trie_node, result):
        if trie_node.value:
            result.add(trie_node.value)
        for x1, y1 in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (
                0 <= x1 < len(board)
                and 0 <= y1 < len(board[0])
                and board[x1][y1] != -1
                and trie_node.links[ord(board[x1][y1]) - ord("a")]
            ):
                ch, board[x1][y1] = board[x1][y1], -1
                self.helper(x1, y1, board, trie_node.links[ord(ch) - ord("a")], result)
                board[x1][y1] = ch
        return

    def findWords(self, board, words):
        trie = Trie()
        for word in words:
            trie.insert(word)
        result = set([])
        for i in range(len(board)):
            for j in range(len(board[0])):
                if trie.root.links[ord(board[i][j]) - ord("a")]:
                    ch, board[i][j] = board[i][j], -1
                    self.helper(
                        i, j, board, trie.root.links[ord(ch) - ord("a")], result
                    )
                    board[i][j] = ch
        return list(result)


class TestWordSearchII(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        solution = Solution()
        board = [
            ["o", "a", "a", "n"],
            ["e", "t", "a", "e"],
            ["i", "h", "k", "r"],
            ["i", "f", "l", "v"],
        ]
        words = ["oath", "pea", "eat", "rain"]
        expected = ["eat", "oath"]
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_example2(self):
        """测试示例2"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = ["abcb"]
        expected = []
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_single_word_found(self):
        """测试找到单个单词"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = ["ab"]
        expected = ["ab"]
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_single_word_not_found(self):
        """测试找不到单个单词"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = ["ac"]
        expected = []
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_word_in_snake_path(self):
        """测试蛇形路径"""
        solution = Solution()
        board = [["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]]
        words = ["abcf"]
        expected = ["abcf"]  # a -> b -> c -> f
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_multiple_words(self):
        """测试多个单词"""
        solution = Solution()
        board = [["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]]
        words = ["abc", "adg", "cfi", "ghi"]
        expected = ["abc", "adg", "cfi", "ghi"]
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_word_requires_revisiting(self):
        """测试需要重复访问的单词（不应该允许）"""
        solution = Solution()
        board = [["a", "b", "a"], ["c", "d", "c"]]
        words = ["abac"]
        expected = []  # 不能重复访问同一个cell
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_duplicate_words(self):
        """测试重复单词（但题目说words是唯一的）"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = ["ab", "ab"]
        expected = ["ab"]
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_long_word(self):
        """测试长单词（最大长度10）"""
        solution = Solution()
        board = [
            ["a", "b", "c", "d", "e"],
            ["f", "g", "h", "i", "j"],
            ["k", "l", "m", "n", "o"],
        ]
        words = ["abcdefghij"]  # 长度10，需要蛇形路径
        expected = []
        result = solution.findWords(board, words)
        # 这个单词可能需要特定路径
        self.assertEqual(result, expected)

    def test_all_same_characters(self):
        """测试所有相同字符"""
        solution = Solution()
        board = [["a", "a", "a"], ["a", "a", "a"], ["a", "a", "a"]]
        words = ["aa", "aaa", "aaaaa"]
        expected = ["aa", "aaa", "aaaaa"]
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_empty_board(self):
        """测试空棋盘（约束不允许，但测试边界）"""
        solution = Solution()
        board = []
        words = ["a"]
        expected = []
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_empty_words(self):
        """测试空单词列表"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = []
        expected = []
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_words_not_in_board(self):
        """测试单词不在棋盘中"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = ["xyz", "abc", "def"]
        expected = []
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_overlapping_words(self):
        """测试重叠单词"""
        solution = Solution()
        board = [["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]]
        words = ["abc", "abef", "adg"]
        expected = ["abc", "adg"]  # "abef" 需要走 a->b->e->f 但b->e不是相邻的
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_large_board(self):
        """测试大棋盘（12x12）"""
        solution = Solution()
        board = [["a" for _ in range(12)] for _ in range(12)]
        words = ["a" * i for i in range(1, 11)]
        expected = words
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_large_words_list(self):
        """测试大量单词"""
        solution = Solution()
        board = [["a", "b"], ["c", "d"]]
        words = ["ab", "ac", "ad", "bc", "bd", "cd", "abc", "abd", "acd", "bcd", "abcd"]
        expected = ["ab", "ac", "ad", "bc", "bd", "cd", "abc", "abd", "acd", "bcd"]
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_zigzag_path(self):
        """测试之字形路径"""
        solution = Solution()
        board = [["a", "b", "c"], ["h", "i", "d"], ["g", "f", "e"]]
        words = ["abcdefghi"]  # 环形路径
        expected = ["abcdefghi"]
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_multiple_paths_same_word(self):
        """测试同一个单词有多条路径"""
        solution = Solution()
        board = [["a", "b", "a"], ["b", "a", "b"], ["a", "b", "a"]]
        words = ["aba"]
        expected = ["aba"]
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_case_sensitivity(self):
        """测试大小写（题目要求小写）"""
        solution = Solution()
        board = [["A", "B"], ["C", "D"]]
        words = ["AB"]
        # 使用大写字母不应该匹配小写转换
        expected = ["AB"]
        result = solution.findWords(board, words)
        self.assertEqual(result, expected)

    def test_short_and_long_words(self):
        """测试短词和长词混合"""
        solution = Solution()
        board = [["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]]
        words = ["a", "ab", "abc", "abcd"]
        expected = ["a", "ab", "abc"]
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))

    def test_words_with_adjacent_letters(self):
        """测试相邻字母单词"""
        solution = Solution()
        board = [["a", "b", "c"], ["d", "e", "f"], ["g", "h", "i"]]
        words = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]
        expected = ["a", "b", "c", "d", "e", "f", "g", "h", "i"]
        result = solution.findWords(board, words)
        self.assertEqual(sorted(result), sorted(expected))


if __name__ == "__main__":
    unittest.main()
