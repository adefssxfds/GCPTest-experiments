import pytest
from two_sum import two_sum, two_sum_brute_force

def test_two_sum():
    # Test case 1: Positive scenario
    nums = [2, 7, 11, 15]
    target = 9
    expected = [0, 1]
    assert two_sum(nums, target) == expected

    # Test case 2: Test with negative numbers
    nums = [-1, -2, -3, -4]
    target = -6
    expected = [1, 3]
    assert two_sum(nums, target) == expected

    # Test case 3: Test with duplicate elements
    nums = [3, 2, 4, 3]
    target = 6
    expected = [1, 2]
    assert two_sum(nums, target) == expected

def test_two_sum_brute_force():
    # Test case 1: Positive scenario
    nums = [2, 7, 11, 15]
    target = 9
    expected = [0, 1]
    assert two_sum_brute_force(nums, target) == expected

    # Test case 2: Test with negative numbers
    nums = [-1, -2, -3, -4]
    target = -6
    expected = [1, 3]
    assert two_sum_brute_force(nums, target) == expected

    # Test case 3: Test with duplicate elements
    nums = [3, 2, 4, 3]
    target = 6
    expected = [0, 3]
    assert two_sum_brute_force(nums, target) == expected

def test_two_sum_invalid_input():
    # Test case 1: Empty list
    nums = []
    target = 9
    with pytest.raises(ValueError):
        two_sum(nums, target)

    # Test case 2: List with single element
    nums = [9]
    target = 9
    with pytest.raises(ValueError):
        two_sum(nums, target)

    # Test case 3: List with multiple elements but no pair sums to target
    nums = [1, 2, 3, 4]
    target = 9
    with pytest.raises(ValueError):
        two_sum(nums, target)

def test_two_sum_brute_force_invalid_input():
    # Test case 1: Empty list
    nums = []
    target = 9
    with pytest.raises(ValueError):
        two_sum_brute_force(nums, target)

    # Test case 2: List with single element
    nums = [9]
    target = 9
    with pytest.raises(ValueError):
        two_sum_brute_force(nums, target)

    # Test case 3: List with multiple elements but no pair sums to target
    nums = [1, 2, 3, 4]
    target = 9
    with pytest.raises(ValueError):
        two_sum_brute_force(nums, target)