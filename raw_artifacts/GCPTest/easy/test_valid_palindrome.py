from valid_palindrome import is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive

# Test for is_palindrome function
def test_is_palindrome():
    """Test basic palindrome checking function."""
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("race a car")
    assert is_palindrome(" ")


# Test for is_palindrome_preprocessing function
def test_is_palindrome_preprocessing():
    """Test preprocessing-based palindrome checking function."""
    assert is_palindrome_preprocessing("A man, a plan, a canal: Panama")
    assert not is_palindrome_preprocessing("race a car")
    assert is_palindrome_preprocessing(" ")


# Test for is_palindrome_recursive function
def test_is_palindrome_recursive():
    """Test recursive palindrome checking function."""
    assert is_palindrome_recursive("A man, a plan, a canal: Panama")
    assert not is_palindrome_recursive("race a car")
    assert is_palindrome_recursive(" ")


# Test for helper function
def test_helper():
    """Test additional edge cases."""
    # Test left and right pointers not crossing each other
    assert is_palindrome_recursive("A man, a plan, a canal: Panama")
    # Test helper with non-alphanumeric characters
    assert is_palindrome_recursive(".,")
    # Test helper with mixed alphanumeric and non-alphanumeric characters
    assert is_palindrome_recursive("Able was I ere I saw Elba")