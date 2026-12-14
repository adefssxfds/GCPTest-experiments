from maximum_subarray_kadane import Solution

# Test cases for the maxSubArray function
def test_maxSubArray_example1():
    """Test maxSubArray with example 1 input"""
    solution = Solution()
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    expected = 6
    assert solution.maxSubArray(nums) == expected

def test_maxSubArray_example2():
    """Test maxSubArray with example 2 input"""
    solution = Solution()
    nums = [1]
    expected = 1
    assert solution.maxSubArray(nums) == expected

def test_maxSubArray_example3():
    """Test maxSubArray with example 3 input"""
    solution = Solution()
    nums = [5, 4, -1, 7, 8]
    expected = 23
    assert solution.maxSubArray(nums) == expected

def test_maxSubArray_empty_list():
    """Test maxSubArray with empty list input"""
    solution = Solution()
    nums = []
    expected = 0
    assert solution.maxSubArray(nums) == expected

def test_maxSubArray_all_negative():
    """Test maxSubArray with all negative numbers input"""
    solution = Solution()
    nums = [-1, -2, -3, -4]
    expected = -1
    assert solution.maxSubArray(nums) == expected

def test_maxSubArray_all_positive():
    """Test maxSubArray with all positive numbers input"""
    solution = Solution()
    nums = [1, 2, 3, 4]
    expected = 10
    assert solution.maxSubArray(nums) == expected