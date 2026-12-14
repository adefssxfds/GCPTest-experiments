from plus_one import plus_one, plus_one_alternative, plus_one_string_conversion

def test_plus_one():
    # Test case 1: Incrementing a number ending with 9
    assert plus_one([9]) == [1, 0]

    # Test case 2: Incrementing a number with a single digit
    assert plus_one([4, 3, 2, 1]) == [4, 3, 2, 2]

    # Test case 3: Incrementing a number with multiple digits
    assert plus_one([1, 2, 3]) == [1, 2, 4]

def test_plus_one_alternative():
    # Test case 1: Incrementing a number ending with 9
    assert plus_one_alternative([9]) == [1, 0]

    # Test case 2: Incrementing a number with a single digit
    assert plus_one_alternative([4, 3, 2, 1]) == [4, 3, 2, 2]

    # Test case 3: Incrementing a number with multiple digits
    assert plus_one_alternative([1, 2, 3]) == [1, 2, 4]

def test_plus_one_string_conversion():
    # Test case 1: Incrementing a number ending with 9
    assert plus_one_string_conversion([9]) == [1, 0]

    # Test case 2: Incrementing a number with a single digit
    assert plus_one_string_conversion([4, 3, 2, 1]) == [4, 3, 2, 2]

    # Test case 3: Incrementing a number with multiple digits
    assert plus_one_string_conversion([1, 2, 3]) == [1, 2, 4]