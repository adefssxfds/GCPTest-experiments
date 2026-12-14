from single_number import *

def test_single_number():
    """Test single_number function with given examples"""
    assert single_number([2,2,1]) == 1
    assert single_number([4,1,2,1,2]) == 4
    assert single_number([1]) == 1

def test_single_number_hash_set():
    """Test single_number_hash_set function with given examples"""
    assert single_number_hash_set([2,2,1]) == 1
    assert single_number_hash_set([4,1,2,1,2]) == 4
    assert single_number_hash_set([1]) == 1

def test_single_number_counter():
    """Test single_number_counter function with given examples"""
    assert single_number_counter([2,2,1]) == 1
    assert single_number_counter([4,1,2,1,2]) == 4
    assert single_number_counter([1]) == 1

def test_single_number_sum_trick():
    """Test single_number_sum_trick function with given examples"""
    assert single_number_sum_trick([2,2,1]) == 1
    assert single_number_sum_trick([4,1,2,1,2]) == 4
    assert single_number_sum_trick([1]) == 1

def test_single_number_sorting():
    """Test single_number_sorting function with given examples"""
    assert single_number_sorting([2,2,1]) == 1
    assert single_number_sorting([4,1,2,1,2]) == 4
    assert single_number_sorting([1]) == 1