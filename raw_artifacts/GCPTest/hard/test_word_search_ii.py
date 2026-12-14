from word_search_ii import *


def test_insert():
    trie = Trie()
    trie.insert("test")
    assert trie.root.links[ord('t') - ord('a')].value == "test"
    trie.insert("hello")
    assert trie.root.links[ord('h') - ord('a')].value == "hello"


def test_helper():
    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    trie_node = TrieNode()
    trie_node.links[ord('e') - ord('a')] = TrieNode()
    trie_node.links[ord('a') - ord('a')] = TrieNode()
    trie_node.value = "eat"
    result = set()
    Solution().helper(1, 3, board, trie_node, result)
    assert "eat" in result


def test_findWords_example1():
    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    words = ["oath", "pea", "eat", "rain"]
    solution = Solution()
    result = solution.findWords(board, words)
    assert result == ['eat', 'oath']


def test_findWords_example2():
    board = [["a", "b"], ["c", "d"]]
    words = ["abcb"]
    solution = Solution()
    result = solution.findWords(board, words)
    assert result == []


def test_TrieNode():
    node = TrieNode()
    assert node.value is None
    for i in range(26):
        assert node.links[i] is None


def test_Trie_insert():
    trie = Trie()
    trie.insert("hello")
    trie.insert("world")
    assert trie.root.links[ord('h') - ord('a')].value == "hello"
    assert trie.root.links[ord('w') - ord('a')].value == "world"


def test_Solution():
    solution = Solution()
    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    words = ["oath", "pea", "eat", "rain"]
    result = solution.findWords(board, words)
    assert result == ["eat", "oath"]
