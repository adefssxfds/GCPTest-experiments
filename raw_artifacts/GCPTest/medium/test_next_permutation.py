from next_permutation import Solution

from next_permutation import *

def test_next_permutation_1():
    """Test case based on Example 1:
    Input: nums = [1,2,3]
    Output: [1,3,2]"""
    nums = [1,2,3]
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == [1,3,2]

def test_next_permutation_2():
    """Test case based on Example 2:
    Input: nums = [3,2,1]
    Output: [1,2,3]"""
    nums = [3,2,1]
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == [1,2,3]

def test_next_permutation_3():
    """Test case based on Example 3:
    Input: nums = [1,1,5]
    Output: [1,5,1]"""
    nums = [1,1,5]
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == [1,5,1]

def test_next_permutation_empty():
    """Test case with empty list"""
    nums = []
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == []

def test_next_permutation_single_element():
    """Test case with a single element"""
    nums = [1]
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == [1]

def test_next_permutation_descending():
    """Test case with descending order list"""
    nums = [5,4,3,2,1]
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == [5,4,3,2,1]  # Should return the smallest permutation

def test_next_permutation_same_elements():
    """Test case with all elements the same"""
    nums = [1,1,1,1]
    solution = Solution()
    solution.nextPermutation(nums)
    assert nums == [1,1,1,1]  # Should return the same list

# ===== 补充测试（迭代优化） =====

def test_next_permutation_zero_elements():
    nums = []
    Solution().nextPermutation(nums)
    assert nums == [], "Zero elements permutation failed"


def test_next_permutation_descending_with_two_elements():
    nums = [5, 4]
    Solution().nextPermutation(nums)
    assert nums == [4, 5], "Descending permutation with two elements failed"


def test_next_permutation_ascending_with_two_elements():
    nums = [1, 2]
    Solution().nextPermutation(nums)
    assert nums == [2, 1], "Ascending permutation with two elements failed"


def test_next_permutation_descending_with_three_elements():
    nums = [3, 2, 1]
    Solution().nextPermutation(nums)
    assert nums == [3, 1, 2], "Descending permutation with three elements failed"


def test_next_permutation_ascending_with_three_elements():
    nums = [1, 2, 3]
    Solution().nextPermutation(nums)
    assert nums == [1, 3, 2], "Ascending permutation with three elements failed"


# ===== 补充测试（迭代优化） =====

def test_next_permutation_ascending():
    nums = [1, 2, 3]
    Solution().nextPermutation(nums)
    assert nums == [1, 3, 2], "Test failed: Expected the next permutation"

