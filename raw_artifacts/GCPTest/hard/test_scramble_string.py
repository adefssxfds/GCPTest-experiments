import pytest
from scramble_string import Solution

def test_isScramble_same_length():
    '''Test isScramble with same length strings'''
    solution = Solution()
    assert solution.isScramble("great", "rgeat") == True
    assert solution.isScramble("abcde", "caebd") == False
    assert solution.isScramble("a", "a") == True

def test_isScramble_different_length():
    '''Test isScramble with different length strings'''
    solution = Solution()
    with pytest.raises(ValueError):
        solution.isScramble("abc", "abcd")

def test_isScramble_sorted():
    '''Test isScramble with sorted strings'''
    solution = Solution()
    assert solution.isScramble("abc", "cba") == True
    assert solution.isScramble("abc", "abx") == False

def test_isScramble_cache():
    '''Test that isScramble uses cache'''
    solution = Solution()
    solution.isScramble("abc", "cba")
    assert ("abccba") in solution.cache

def test_isScramble_single_character():
    '''Test isScramble with single character strings'''
    solution = Solution()
    assert solution.isScramble("a", "a") == True
    assert solution.isScramble("a", "b") == False