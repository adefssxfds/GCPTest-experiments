from word_break_ii import Solution

def test_wordBreak_example1():
    s = "catsanddog"
    wordDict = ["cat", "cats", "and", "sand", "dog"]
    expected = ["cats and dog", "cat sand dog"]
    solution = Solution()
    assert set(solution.wordBreak(s, wordDict)) == set(expected)

def test_wordBreak_example2():
    s = "pineapplepenapple"
    wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
    expected = ["pine apple pen apple", "pineapple pen apple", "pine applepen apple"]
    solution = Solution()
    assert set(solution.wordBreak(s, wordDict)) == set(expected)

def test_wordBreak_example3():
    s = "catsandog"
    wordDict = ["cats", "dog", "sand", "and", "cat"]
    expected = []
    solution = Solution()
    assert set(solution.wordBreak(s, wordDict)) == set(expected)

def test_dfs():
    s = "catsanddog"
    wordDict = ["cat", "cats", "and", "sand", "dog"]
    expected = ["cats and dog", "cat sand dog"]
    solution = Solution()
    solution.result = []
    solution.dfs(s, wordDict, '')
    assert set(solution.result) == set(expected)

def test_check():
    s = "catsanddog"
    wordDict = ["cat", "cats", "and", "sand", "dog"]
    expected = True
    solution = Solution()
    assert solution.check(s, wordDict) == expected

def test_wordBreak_emptyString():
    s = ""
    wordDict = ["cat", "cats", "and", "sand", "dog"]
    expected = [""]
    solution = Solution()
    assert set(solution.wordBreak(s, wordDict)) == set(expected)

def test_wordBreak_singleWord():
    s = "cat"
    wordDict = ["cat", "cats", "and", "sand", "dog"]
    expected = ["cat"]
    solution = Solution()
    assert set(solution.wordBreak(s, wordDict)) == set(expected)

def test_wordBreak_noMatch():
    s = "noMatch"
    wordDict = ["cat", "cats", "and", "sand", "dog"]
    expected = []
    solution = Solution()
    assert set(solution.wordBreak(s, wordDict)) == set(expected)