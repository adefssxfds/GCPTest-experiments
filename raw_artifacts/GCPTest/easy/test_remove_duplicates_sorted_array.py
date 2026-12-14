from remove_duplicates_sorted_array import (remove_duplicates, remove_duplicates_alternative,
                                           remove_duplicates_set_approach, remove_duplicates_optimized)

def test_remove_duplicates_example_1():
    nums = [1, 1, 2]
    k = remove_duplicates(nums)
    assert k == 2
    assert nums[:k] == [1, 2]

def test_remove_duplicates_example_2():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates(nums)
    assert k == 5
    assert nums[:k] == [0, 1, 2, 3, 4]

def test_remove_duplicates_empty_list():
    nums = []
    k = remove_duplicates(nums)
    assert k == 0
    assert nums == []

def test_remove_duplicates_single_element():
    nums = [1]
    k = remove_duplicates(nums)
    assert k == 1
    assert nums == [1]

def test_remove_duplicates_no_duplicates():
    nums = [1, 2, 3, 4, 5]
    k = remove_duplicates(nums)
    assert k == 5
    assert nums == [1, 2, 3, 4, 5]

def test_remove_duplicates_alternative_example_1():
    nums = [1, 1, 2]
    k = remove_duplicates_alternative(nums)
    assert k == 2
    assert nums[:k] == [1, 2]

def test_remove_duplicates_alternative_example_2():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates_alternative(nums)
    assert k == 5
    assert nums[:k] == [0, 1, 2, 3, 4]

def test_remove_duplicates_alternative_empty_list():
    nums = []
    k = remove_duplicates_alternative(nums)
    assert k == 0
    assert nums == []

def test_remove_duplicates_alternative_single_element():
    nums = [1]
    k = remove_duplicates_alternative(nums)
    assert k == 1
    assert nums == [1]

def test_remove_duplicates_alternative_no_duplicates():
    nums = [1, 2, 3, 4, 5]
    k = remove_duplicates_alternative(nums)
    assert k == 5
    assert nums == [1, 2, 3, 4, 5]

def test_remove_duplicates_set_approach_example_1():
    nums = [1, 1, 2]
    k = remove_duplicates_set_approach(nums)
    assert k == 2
    assert nums[:k] == [1, 2]

def test_remove_duplicates_set_approach_example_2():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates_set_approach(nums)
    assert k == 5
    assert nums[:k] == [0, 1, 2, 3, 4]

def test_remove_duplicates_set_approach_empty_list():
    nums = []
    k = remove_duplicates_set_approach(nums)
    assert k == 0
    assert nums == []

def test_remove_duplicates_set_approach_single_element():
    nums = [1]
    k = remove_duplicates_set_approach(nums)
    assert k == 1
    assert nums == [1]

def test_remove_duplicates_set_approach_no_duplicates():
    nums = [1, 2, 3, 4, 5]
    k = remove_duplicates_set_approach(nums)
    assert k == 5
    assert nums == [1, 2, 3, 4, 5]

def test_remove_duplicates_optimized_example_1():
    nums = [1, 1, 2]
    k = remove_duplicates_optimized(nums)
    assert k == 2
    assert nums[:k] == [1, 2]

def test_remove_duplicates_optimized_example_2():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates_optimized(nums)
    assert k == 5
    assert nums[:k] == [0, 1, 2, 3, 4]

def test_remove_duplicates_optimized_empty_list():
    nums = []
    k = remove_duplicates_optimized(nums)
    assert k == 0
    assert nums == []

def test_remove_duplicates_optimized_single_element():
    nums = [1]
    k = remove_duplicates_optimized(nums)
    assert k == 1
    assert nums == [1]

def test_remove_duplicates_optimized_no_duplicates():
    nums = [1, 2, 3, 4, 5]
    k = remove_duplicates_optimized(nums)
    assert k == 5
    assert nums == [1, 2, 3, 4, 5]