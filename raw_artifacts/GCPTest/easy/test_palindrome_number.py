from palindrome_number import (is_palindrome, is_palindrome_string_conversion,
                               is_palindrome_full_reversal, is_palindrome_recursive,
                               is_palindrome_list_approach)

# Test for is_palindrome function
# Test for is_palindrome function
def test_is_palindrome_positive():
    """Test positive palindrome number."""
    assert is_palindrome(121)


def test_is_palindrome_negative():
    """Test negative number (not a palindrome)."""
    assert not is_palindrome(-121)


def test_is_palindrome_zero():
    """Test zero (palindrome)."""
    assert is_palindrome(0)


def test_is_palindrome_single_digit():
    """Test single digit number."""
    assert is_palindrome(5)


def test_is_palindrome_even_digits():
    """Test even digit palindrome."""
    assert is_palindrome(1221)


def test_is_palindrome_odd_digits():
    """Test odd digit palindrome."""
    assert is_palindrome(12321)


def test_is_palindrome_not_palindrome():
    """Test non-palindrome number."""
    assert not is_palindrome(123)


def test_is_palindrome_ends_with_zero():
    """Test number ending with zero."""
    assert not is_palindrome(10)


# Test for is_palindrome_string_conversion function
def test_is_palindrome_string_conversion_positive():
    """Test string conversion method with positive palindrome."""
    assert is_palindrome_string_conversion(121)


def test_is_palindrome_string_conversion_negative():
    """Test string conversion method with negative number."""
    assert not is_palindrome_string_conversion(-121)


def test_is_palindrome_string_conversion_zero():
    """Test string conversion method with zero."""
    assert is_palindrome_string_conversion(0)


# Test for is_palindrome_full_reversal function
def test_is_palindrome_full_reversal_positive():
    """Test full reversal method with positive palindrome."""
    assert is_palindrome_full_reversal(121)


def test_is_palindrome_full_reversal_negative():
    """Test full reversal method with negative number."""
    assert not is_palindrome_full_reversal(-121)


def test_is_palindrome_full_reversal_zero():
    """Test full reversal method with zero."""
    assert is_palindrome_full_reversal(0)


# Test for is_palindrome_recursive function
def test_is_palindrome_recursive_positive():
    """Test recursive method with positive palindrome."""
    assert is_palindrome_recursive(121)


def test_is_palindrome_recursive_negative():
    """Test recursive method with negative number."""
    assert not is_palindrome_recursive(-121)


def test_is_palindrome_recursive_zero():
    """Test recursive method with zero."""
    assert is_palindrome_recursive(0)


# Test for is_palindrome_list_approach function
def test_is_palindrome_list_approach_positive():
    """Test list approach with positive palindrome."""
    assert is_palindrome_list_approach(121)


def test_is_palindrome_list_approach_negative():
    """Test list approach with negative number."""
    assert not is_palindrome_list_approach(-121)


def test_is_palindrome_list_approach_zero():
    """Test list approach with zero."""
    assert is_palindrome_list_approach(0)