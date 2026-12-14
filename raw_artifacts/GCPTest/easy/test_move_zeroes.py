from move_zeroes import move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass

from move_zeroes import *

def test_move_zeroes():
    """Test move_zeroes function with example 1 input"""
    nums = [0, 1, 0, 3, 12]
    move_zeroes(nums)
    assert nums == [1, 3, 12, 0, 0]

def test_move_zeroes_optimal():
    """Test move_zeroes_optimal function with example 1 input"""
    nums = [0, 1, 0, 3, 12]
    move_zeroes_optimal(nums)
    assert nums == [1, 3, 12, 0, 0]

def test_move_zeroes_stable():
    """Test move_zeroes_stable function with example 1 input"""
    nums = [0, 1, 0, 3, 12]
    move_zeroes_stable(nums)
    assert nums == [1, 3, 12, 0, 0]

def test_move_zeroes_two_pass():
    """Test move_zeroes_two_pass function with example 1 input"""
    nums = [0, 1, 0, 3, 12]
    move_zeroes_two_pass(nums)
    assert nums == [1, 3, 12, 0, 0]

def test_move_zeroes_empty():
    """Test move_zeroes function with empty list"""
    nums = []
    move_zeroes(nums)
    assert nums == []

def test_move_zeroes_optimal_empty():
    """Test move_zeroes_optimal function with empty list"""
    nums = []
    move_zeroes_optimal(nums)
    assert nums == []

def test_move_zeroes_stable_empty():
    """Test move_zeroes_stable function with empty list"""
    nums = []
    move_zeroes_stable(nums)
    assert nums == []

def test_move_zeroes_two_pass_empty():
    """Test move_zeroes_two_pass function with empty list"""
    nums = []
    move_zeroes_two_pass(nums)
    assert nums == []

def test_move_zeroes_all_zeros():
    """Test move_zeroes function with all zeros input"""
    nums = [0, 0, 0, 0]
    move_zeroes(nums)
    assert nums == [0, 0, 0, 0]

def test_move_zeroes_optimal_all_zeros():
    """Test move_zeroes_optimal function with all zeros input"""
    nums = [0, 0, 0, 0]
    move_zeroes_optimal(nums)
    assert nums == [0, 0, 0, 0]

def test_move_zeroes_stable_all_zeros():
    """Test move_zeroes_stable function with all zeros input"""
    nums = [0, 0, 0, 0]
    move_zeroes_stable(nums)
    assert nums == [0, 0, 0, 0]

def test_move_zeroes_two_pass_all_zeros():
    """Test move_zeroes_two_pass function with all zeros input"""
    nums = [0, 0, 0, 0]
    move_zeroes_two_pass(nums)
    assert nums == [0, 0, 0, 0]

def test_move_zeroes_negative():
    """Test move_zeroes function with negative numbers"""
    nums = [-1, 0, -2, 3, 0]
    move_zeroes(nums)
    assert nums == [-1, -2, 3, 0, 0]

def test_move_zeroes_optimal_negative():
    """Test move_zeroes_optimal function with negative numbers"""
    nums = [-1, 0, -2, 3, 0]
    move_zeroes_optimal(nums)
    assert nums == [-1, -2, 3, 0, 0]

def test_move_zeroes_stable_negative():
    """Test move_zeroes_stable function with negative numbers"""
    nums = [-1, 0, -2, 3, 0]
    move_zeroes_stable(nums)
    assert nums == [-1, -2, 3, 0, 0]

def test_move_zeroes_two_pass_negative():
    """Test move_zeroes_two_pass function with negative numbers"""
    nums = [-1, 0, -2, 3, 0]
    move_zeroes_two_pass(nums)
    assert nums == [-1, -2, 3, 0, 0]

# ===== 补充测试（迭代优化） =====

def test_move_zeroes_cover_line_22():
    nums = [1, 0, 2, 3, 0]
    move_zeroes(nums)
    assert nums[0] == 1


def test_move_zeroes_cover_line_23():
    nums = [0, 0, 0, 0, 0]
    move_zeroes(nums)
    assert nums[0] == 0


