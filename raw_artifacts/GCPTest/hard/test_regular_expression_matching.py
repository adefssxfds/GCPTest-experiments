from regular_expression_matching import Solution

def test_isMatch_empty_string():
    """Test if the input string is empty"""
    s = ""
    p = ""
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_match_only_dot():
    """Test if the pattern contains only dot"""
    s = "a"
    p = "."
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_match_with_star():
    """Test if the pattern contains only star"""
    s = "a"
    p = "*"
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_match_with_dot_and_star():
    """Test if the pattern contains dot and star"""
    s = "ab"
    p = ".*"
    solution = Solution()
    assert solution.isMatch(s, p) == True

def test_isMatch_match_with_dot_and_star_not_match():
    """Test if the pattern contains dot and star but not match"""
    s = "ab"
    p = ".*c"
    solution = Solution()
    assert solution.isMatch(s, p) == False

def test_isMatch_match_with_dot_and_star_and_match():
    """Test if the pattern contains dot, star and match"""
    s = "ab"
    p = ".*c*"
    solution = Solution()
    assert solution.isMatch(s, p) == True