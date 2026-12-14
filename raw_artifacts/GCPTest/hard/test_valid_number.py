from valid_number import Solution

def test_isNumber_valid_numbers():
    """Test valid numbers according to the provided examples."""
    solution = Solution()
    valid_numbers = [
        "2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3", "3e+7", "+6e-1",
        "53.5e93", "-123.456e789"
    ]
    for number in valid_numbers:
        assert solution.isNumber(number) == True

def test_isNumber_invalid_numbers():
    """Test invalid numbers according to the provided examples."""
    solution = Solution()
    invalid_numbers = [
        "abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53"
    ]
    for number in invalid_numbers:
        assert solution.isNumber(number) == False

def test_isNumber_empty_string():
    """Test empty string which should not be considered as a valid number."""
    solution = Solution()
    assert solution.isNumber("") == False

def test_isNumber_space_string():
    """Test string with only spaces which should not be considered as a valid number."""
    solution = Solution()
    assert solution.isNumber("   ") == False

def test_isNumber_zero():
    """Test the number '0' which is a valid number."""
    solution = Solution()
    assert solution.isNumber("0") == True

def test_isNumber_negative_zero():
    """Test the negative number '-0' which is a valid number."""
    solution = Solution()
    assert solution.isNumber("-0") == True

def test_isNumber_space_around_sign():
    """Test numbers with spaces around the sign which should still be considered valid."""
    solution = Solution()
    assert solution.isNumber(" +2 ") == True
    assert solution.isNumber(" -0.1 ") == True