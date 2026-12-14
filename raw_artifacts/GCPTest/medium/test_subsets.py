from subsets import Solution

def test_subsets_example_1():
    """Test the output for input [1,2,3] as per Example 1."""
    solution = Solution()
    result = solution.subsets([1, 2, 3])
    expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    assert result == expected

def test_subsets_example_2():
    """Test the output for input [0] as per Example 2."""
    solution = Solution()
    result = solution.subsets([0])
    expected = [[], [0]]
    assert result == expected

def test_subsets_empty_input():
    """Test the output for empty input list."""
    solution = Solution()
    result = solution.subsets([])
    expected = [[]]
    assert result == expected

def test_subsets_single_element():
    """Test the output for single element input list."""
    solution = Solution()
    result = solution.subsets([1])
    expected = [[], [1]]
    assert result == expected

def test_subsets_negative_numbers():
    """Test the output for input list with negative numbers."""
    solution = Solution()
    result = solution.subsets([-1, -2, -3])
    expected = [[], [-1], [-2], [-1, -2], [-3], [-1, -3], [-2, -3], [-1, -2, -3]]
    assert result == expected