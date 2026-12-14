from substring_with_concatenation import Solution

def test_findSubstring_example1():
    s = "barfoothefoobarman"
    words = ["foo", "bar"]
    expected = [0, 9]
    solution = Solution()
    assert solution.findSubstring(s, words) == expected

def test_findSubstring_example2():
    s = "wordgoodgoodgoodbestword"
    words = ["word", "good", "best", "word"]
    expected = []
    solution = Solution()
    assert solution.findSubstring(s, words) == expected

def test_findSubstring_example3():
    s = "barfoofoobarthefoobarman"
    words = ["bar", "foo", "the"]
    expected = [6, 9, 12]
    solution = Solution()
    assert solution.findSubstring(s, words) == expected

def test_findSubstring_empty_string():
    s = ""
    words = ["foo", "bar"]
    expected = []
    solution = Solution()
    assert solution.findSubstring(s, words) == expected

def test_findSubstring_empty_words():
    s = "barfoothefoobarman"
    words = []
    expected = []
    solution = Solution()
    assert solution.findSubstring(s, words) == expected

def test_findSubstring_empty_result():
    s = "barfoothefoobarman"
    words = ["foo", "bar", "baz"]
    expected = []
    solution = Solution()
    assert solution.findSubstring(s, words) == expected

def test_findSubstring_no_substring():
    s = "barfoothefoobarman"
    words = ["foo", "bar", "the", "man"]
    expected = []
    solution = Solution()
    assert solution.findSubstring(s, words) == expected