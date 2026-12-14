import unittest


# ================= 你的原始代码部分 =================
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


# ================================================


# ================= 测试代码部分 =================
class TestWordSearchII(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试题目中的示例 1"""
        board = [
            ["o", "a", "a", "n"],
            ["e", "t", "a", "e"],
            ["i", "h", "k", "r"],
            ["i", "f", "l", "v"],
        ]
        words = ["oath", "pea", "eat", "rain"]
        expected = ["eat", "oath"]
        # 因为题目允许返回任意顺序，所以使用 sorted() 进行比较
        self.assertEqual(
            sorted(self.solution.findWords(board, words)), sorted(expected)
        )

    def test_example_2(self):
        """测试题目中的示例 2 (无法构成单词)"""
        board = [["a", "b"], ["c", "d"]]
        words = ["abcb"]
        expected = []
        self.assertEqual(self.solution.findWords(board, words), expected)

    def test_single_cell_board(self):
        """测试 1x1 的极小棋盘"""
        board = [["a"]]
        words = ["a", "b"]
        expected = ["a"]
        self.assertEqual(
            sorted(self.solution.findWords(board, words)), sorted(expected)
        )

    def test_no_matching_words(self):
        """测试字典中的单词在棋盘上完全找不到"""
        board = [["a", "b"], ["c", "d"]]
        words = ["xyz", "efg"]
        expected = []
        self.assertEqual(self.solution.findWords(board, words), expected)

    def test_multiple_paths_same_word(self):
        """测试同一个单词在棋盘上有多种拼写路径，结果应去重"""
        board = [["a", "a"], ["a", "a"]]
        words = ["aa"]
        expected = ["aa"]
        self.assertEqual(
            sorted(self.solution.findWords(board, words)), sorted(expected)
        )

    def test_prefix_pruning(self):
        """测试前缀剪枝：字典中有前缀相同的单词"""
        board = [["a", "b"], ["c", "d"]]
        # "ab" 和 "abcd" 都可以找到
        words = ["ab", "abcd", "xyz"]
        expected = ["ab", "abcd"]
        self.assertEqual(
            sorted(self.solution.findWords(board, words)), sorted(expected)
        )

    def test_empty_words_list(self):
        """测试空单词列表"""
        board = [["a", "b"], ["c", "d"]]
        words = []
        expected = []
        self.assertEqual(self.solution.findWords(board, words), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
