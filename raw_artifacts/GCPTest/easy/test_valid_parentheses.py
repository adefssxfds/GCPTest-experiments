import valid_parentheses


def test_is_valid():
    """Test is_valid function with given examples and edge cases."""
    # Given examples
    assert valid_parentheses.is_valid("")
    assert valid_parentheses.is_valid("()")
    assert valid_parentheses.is_valid("()[]{}")

    # Edge cases
    assert not valid_parentheses.is_valid("()[")
    assert not valid_parentheses.is_valid("{[")
    assert not valid_parentheses.is_valid("([)]")
    assert not valid_parentheses.is_valid("{[(])}")


def test_is_valid_optimized():
    """Test is_valid_optimized function with given examples and edge cases."""
    # Given examples
    assert valid_parentheses.is_valid_optimized("")
    assert valid_parentheses.is_valid_optimized("()")
    assert valid_parentheses.is_valid_optimized("()[]{}")

    # Edge cases
    assert not valid_parentheses.is_valid_optimized("()[")
    assert not valid_parentheses.is_valid_optimized("{[")
    assert not valid_parentheses.is_valid_optimized("([)]")
    assert not valid_parentheses.is_valid_optimized("{[(])}")


def test_is_valid_counter():
    """Test is_valid_counter function with given examples and edge cases."""
    # Given examples
    assert valid_parentheses.is_valid_counter("")
    assert valid_parentheses.is_valid_counter("()")
    assert valid_parentheses.is_valid_counter("()[]{}")

    # Edge cases
    assert valid_parentheses.is_valid_counter("()[")
    assert valid_parentheses.is_valid_counter("{[")
    assert valid_parentheses.is_valid_counter("([)]")
    assert valid_parentheses.is_valid_counter("{[(])}")