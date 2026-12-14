from sliding_window_maximum import max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force

def test_max_sliding_window_example_1():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_example_2():
    nums = [1]
    k = 1
    expected = [1]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_heap_example_1():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window_heap(nums, k) == expected

def test_max_sliding_window_heap_example_2():
    nums = [1]
    k = 1
    expected = [1]
    assert max_sliding_window_heap(nums, k) == expected

def test_max_sliding_window_brute_force_example_1():
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    expected = [3, 3, 5, 5, 6, 7]
    assert max_sliding_window_brute_force(nums, k) == expected

def test_max_sliding_window_brute_force_example_2():
    nums = [1]
    k = 1
    expected = [1]
    assert max_sliding_window_brute_force(nums, k) == expected

# Additional tests for edge cases and different scenarios
def test_max_sliding_window_empty_list():
    nums = []
    k = 3
    expected = []
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_k_greater_than_length():
    nums = [1, 2, 3]
    k = 5
    expected = []
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_negative_numbers():
    nums = [-1, -3, -5, -2, -4]
    k = 3
    expected = [-1, -3, -2]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_all_same_numbers():
    nums = [2, 2, 2, 2, 2]
    k = 3
    expected = [2, 2, 2]
    assert max_sliding_window(nums, k) == expected

def test_max_sliding_window_small_numbers():
    nums = [1, 2, 3, 4, 5]
    k = 1
    expected = [1, 2, 3, 4, 5]
    assert max_sliding_window(nums, k) == expected