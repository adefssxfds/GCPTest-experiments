from search_insert_position import search_insert

def test_search_insert_example1():
    nums = [1,3,5,6]
    target = 5
    expected = 2
    assert search_insert(nums, target) == expected

def test_search_insert_example2():
    nums = [1,3,5,6]
    target = 2
    expected = 1
    assert search_insert(nums, target) == expected

def test_search_insert_example3():
    nums = [1,3,5,6]
    target = 7
    expected = 4
    assert search_insert(nums, target) == expected

def test_search_insert_edge_case():
    nums = [1]
    target = 1
    expected = 0
    assert search_insert(nums, target) == expected

def test_search_insert_insert_at_start():
    nums = [2, 3, 4]
    target = 1
    expected = 0
    assert search_insert(nums, target) == expected

def test_search_insert_insert_at_end():
    nums = [1, 2, 3]
    target = 4
    expected = 3
    assert search_insert(nums, target) == expected

def test_search_insert_insert_in_middle():
    nums = [1, 2, 3, 5, 6]
    target = 4
    expected = 3
    assert search_insert(nums, target) == expected