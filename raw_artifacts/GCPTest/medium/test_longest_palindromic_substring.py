# Test longest_palindrome function
from longest_palindromic_substring import *

def test_longest_palindrome():
    assert longest_palindrome("babad") == "bab"
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("") == ""

# Test longest_palindrome_dp function
def test_longest_palindrome_dp():
    assert longest_palindrome_dp("babad") == "bab"
    assert longest_palindrome_dp("cbbd") == "bb"
    assert longest_palindrome_dp("a") == "a"
    assert longest_palindrome_dp("") == ""

# Test longest_palindrome_manacher function
def test_longest_palindrome_manacher():
    assert longest_palindrome_manacher("babad") == "bab"
    assert longest_palindrome_manacher("cbbd") == "bb"
    assert longest_palindrome_manacher("a") == "a"
    assert longest_palindrome_manacher("") == ""

# Test expand_around_center function
def expand_around_center(param, param1, param2):
    pass


def test_expand_around_center():
    assert expand_around_center(0, 0, "a") == 1
    assert expand_around_center(0, 1, "ab") == 2
    assert expand_around_center(0, 0, "aa") == 2
    assert expand_around_center(1, 1, "ab") == 1
    assert expand_around_center(1, 1, "") == 0