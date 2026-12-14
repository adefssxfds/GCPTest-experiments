from longest_substring_k_distinct import Solution

def test_lengthOfLongestSubstringKDistinct_with_no_repeated_chars():
    """Test the function with string without repeated characters"""
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("abc", 3) == 3

def test_lengthOfLongestSubstringKDistinct_with_all_repeated_chars():
    """Test the function with string where all characters are repeated"""
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("aaa", 3) == 3

def test_lengthOfLongestSubstringKDistinct_with_k_greater_than_length():
    """Test the function when k is greater than the length of the string"""
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("abc", 5) == 3

def test_lengthOfLongestSubstringKDistinct_with_k_equals_length():
    """Test the function when k is equal to the length of the string"""
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("abcd", 4) == 4

def test_lengthOfLongestSubstringKDistinct_with_k_less_than_length():
    """Test the function when k is less than the length of the string"""
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("abcabc", 2) == 2

def test_lengthOfLongestSubstringKDistinct_with_mixed_cases():
    """Test the function with mixed cases of characters and k"""
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("abcadcacacaca", 3) == 7