from longest_consecutive_sequence import Solution

def test_longestConsecutive_example1():
    '''Test Example 1 from the problem statement'''
    nums = [100, 4, 200, 1, 3, 2]
    expected_output = 4
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_example2():
    '''Test Example 2 from the problem statement'''
    nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    expected_output = 9
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_example3():
    '''Test Example 3 from the problem statement'''
    nums = [1, 0, 1, 2]
    expected_output = 3
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_empty_list():
    '''Test with an empty list'''
    nums = []
    expected_output = 0
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_all_same():
    '''Test with all elements the same'''
    nums = [1, 1, 1, 1]
    expected_output = 1
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_negative_numbers():
    '''Test with negative numbers'''
    nums = [-1, -3, -2, -4, -5]
    expected_output = 5
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_large_numbers():
    '''Test with large numbers'''
    nums = [1e9, 1e9+1, 1e9+2, 1e9+3]
    expected_output = 4
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output

def test_longestConsecutive_large_numbers_negative():
    '''Test with large numbers and negative'''
    nums = [1e9, -1e9, 1e9-1, -1e9+1]
    expected_output = 4
    solution = Solution()
    result = solution.longestConsecutive(nums)
    assert result == expected_output