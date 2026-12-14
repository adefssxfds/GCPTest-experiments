from palindrome_partitioning_ii import Solution

def test_minCut_empty_string():
    """Test minCut function with an empty string"""
    solution = Solution()
    result = solution.minCut("")
    assert result == 0, "The min cut should be 0 for an empty string"

def test_minCut_single_character():
    """Test minCut function with a single character string"""
    solution = Solution()
    result = solution.minCut("a")
    assert result == 0, "The min cut should be 0 for a single character string"

def test_minCut_two_character_palindrome():
    """Test minCut function with a two character palindrome string"""
    solution = Solution()
    result = solution.minCut("aa")
    assert result == 0, "The min cut should be 0 for a two character palindrome string"

def test_minCut_two_character_non_palindrome():
    """Test minCut function with a two character non-palindrome string"""
    solution = Solution()
    result = solution.minCut("ab")
    assert result == 1, "The min cut should be 1 for a two character non-palindrome string"

def test_minCut_multiple_character_palindrome():
    """Test minCut function with a multiple character palindrome string"""
    solution = Solution()
    result = solution.minCut("abba")
    assert result == 0, "The min cut should be 0 for a multiple character palindrome string"

def test_minCut_multiple_character_non_palindrome():
    """Test minCut function with a multiple character non-palindrome string"""
    solution = Solution()
    result = solution.minCut("abcd")
    assert result == 3, "The min cut should be 1 for a multiple character non-palindrome string"

def test_minCut_multiple_character_mixed_palindrome():
    """Test minCut function with a multiple character mixed palindrome string"""
    solution = Solution()
    result = solution.minCut("aabbcc")
    assert result == 2, "The min cut should be 1 for a multiple character mixed palindrome string"