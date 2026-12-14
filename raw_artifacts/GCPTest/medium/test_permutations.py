from permutations import Solution

def test_permute_example1():
    """Test the permute function with input [1, 2, 3] and compare with expected output."""
    solution = Solution()
    nums = [1, 2, 3]
    expected_output = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert solution.permute(nums) == expected_output

def test_permute_example2():
    """Test the permute function with input [0, 1] and compare with expected output."""
    solution = Solution()
    nums = [0, 1]
    expected_output = [[0, 1], [1, 0]]
    assert solution.permute(nums) == expected_output

def test_permute_example3():
    """Test the permute function with input [1] and compare with expected output."""
    solution = Solution()
    nums = [1]
    expected_output = [[1]]
    assert solution.permute(nums) == expected_output

def test_permute_empty():
    """Test the permute function with empty input and expect an empty output."""
    solution = Solution()
    nums = []
    expected_output = []
    assert solution.permute(nums) == expected_output

def test_permute_single_element():
    """Test the permute function with a single element input and expect a single-element output."""
    solution = Solution()
    nums = [1]
    expected_output = [[1]]
    assert solution.permute(nums) == expected_output

def test_permute_negative():
    """Test the permute function with negative numbers and compare with expected output."""
    solution = Solution()
    nums = [-1, -2, -3]
    expected_output = [[-1, -2, -3], [-1, -3, -2], [-2, -1, -3], [-2, -3, -1], [-3, -1, -2], [-3, -2, -1]]
    assert solution.permute(nums) == expected_output

def test_permute_large_numbers():
    """Test the permute function with large numbers and compare with expected output."""
    solution = Solution()
    nums = [10, 20, 30]
    expected_output = [[10, 20, 30], [10, 30, 20], [20, 10, 30], [20, 30, 10], [30, 10, 20], [30, 20, 10]]
    assert solution.permute(nums) == expected_output