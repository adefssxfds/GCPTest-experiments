from remove_element import remove_element

def test_remove_element_example_1():
    """Test Example 1 from the requirements."""
    nums = [3, 2, 2, 3]
    val = 3
    expected_k = 2
    result = remove_element(nums, val)
    assert result == expected_k
    assert nums[:expected_k] == [2, 2]

def test_remove_element_example_2():
    """Test Example 2 from the requirements."""
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    val = 2
    expected_k = 5
    result = remove_element(nums, val)
    assert result == expected_k
    assert nums[:expected_k] == [0, 1, 4, 0, 3]

def test_remove_element_empty_list():
    """Test with an empty list."""
    nums = []
    val = 1
    expected_k = 0
    result = remove_element(nums, val)
    assert result == expected_k
    assert nums == []

def test_remove_element_no_occurrences():
    """Test when val does not exist in nums."""
    nums = [1, 2, 3, 4]
    val = 5
    expected_k = 4
    result = remove_element(nums, val)
    assert result == expected_k
    assert nums == [1, 2, 3, 4]

def test_remove_element_all_occurrences():
    """Test when val exists in all elements of nums."""
    nums = [1, 2, 2, 2, 2]
    val = 2
    expected_k = 1
    result = remove_element(nums, val)
    assert result == expected_k
    assert nums == [1]