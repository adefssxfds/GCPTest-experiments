from missing_number import missing_number, missing_number_xor, missing_number_set

def test_missing_number_example_1():
    nums = [3, 0, 1]
    assert missing_number(nums) == 2

def test_missing_number_example_2():
    nums = [0, 1]
    assert missing_number(nums) == 2

def test_missing_number_example_3():
    nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
    assert missing_number(nums) == 8

def test_missing_number_empty():
    nums = []
    assert missing_number(nums) == 0

def test_missing_number_single():
    nums = [0]
    assert missing_number(nums) == 1

def test_missing_number_full_range():
    nums = list(range(10000))
    assert missing_number(nums) == 10000

def test_missing_number_xor_example_1():
    nums = [3, 0, 1]
    assert missing_number_xor(nums) == 2

def test_missing_number_xor_example_2():
    nums = [0, 1]
    assert missing_number_xor(nums) == 2

def test_missing_number_xor_example_3():
    nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
    assert missing_number_xor(nums) == 8

def test_missing_number_xor_empty():
    nums = []
    assert missing_number_xor(nums) == 0

def test_missing_number_xor_single():
    nums = [0]
    assert missing_number_xor(nums) == 0

def test_missing_number_xor_full_range():
    nums = list(range(10000))
    assert missing_number_xor(nums) == 10000

def test_missing_number_set_example_1():
    nums = [3, 0, 1]
    assert missing_number_set(nums) == 2

def test_missing_number_set_example_2():
    nums = [0, 1]
    assert missing_number_set(nums) == 2

def test_missing_number_set_example_3():
    nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
    assert missing_number_set(nums) == 8

def test_missing_number_set_empty():
    nums = []
    assert missing_number_set(nums) == 0

def test_missing_number_set_single():
    nums = [0]
    assert missing_number_set(nums) == 1

def test_missing_number_set_full_range():
    nums = list(range(10000))
    assert missing_number_set(nums) == 10000