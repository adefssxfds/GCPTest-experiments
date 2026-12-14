from word_ladder import Solution

def test_ladderLength_beginEndSame():
    """Test ladderLength with beginWord and endWord being the same"""
    solution = Solution()
    assert solution.ladderLength("hit", "hit", ["hit"]) == 1

def test_ladderLength_endWordNotInList():
    """Test ladderLength with endWord not in wordList"""
    solution = Solution()
    assert solution.ladderLength("hit", "cog", ["hit"]) == 0

def test_ladderLength_multipleSteps():
    """Test ladderLength with multiple steps to reach endWord"""
    solution = Solution()
    assert solution.ladderLength("hit", "cog", ["hit", "hot", "dot", "dog", "lot", "log", "cog"]) == 5

def test_ladderLength_noSolution():
    """Test ladderLength with no solution available"""
    solution = Solution()
    assert solution.ladderLength("hit", "cog", ["hot", "dog", "lot", "log"]) == 0

def test_ladderLength_multipleSteps_withBeginWordNotInList():
    """Test ladderLength with multiple steps and beginWord not in wordList"""
    solution = Solution()
    assert solution.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5