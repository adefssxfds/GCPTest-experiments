from wildcard_matching import Solution

def test_isMatch_empty_string():
    """Test with both input string and pattern as empty."""
    s = ""
    p = ""
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_single_character():
    """Test with input string and pattern with single character."""
    s = "a"
    p = "a"
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_with_question_mark():
    """Test with input string and pattern with '?' character."""
    s = "ab"
    p = "a?"
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_with_asterisk():
    """Test with input string and pattern with '*' character."""
    s = "ab"
    p = "a*"
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_with_multiple_asterisks():
    """Test with input string and pattern with multiple '*' characters."""
    s = "ab"
    p = "a*b"
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_with_asterisk_at_end():
    """Test with input string and pattern with '*' character at the end."""
    s = "ab"
    p = "a*c"
    solution = Solution()
    assert solution.isMatch(s, p) == False

def test_isMatch_with_asterisk_in_middle():
    """Test with input string and pattern with '*' character in the middle."""
    s = "ab"
    p = "a*ab"
    solution = Solution()
    assert solution.isMatch(s, p) == True