from maximal_rectangle import Solution

from maximal_rectangle import *

def test_largestRectangleArea_empty():
    """Test the largestRectangleArea function with an empty list."""
    solution = Solution()
    assert solution.largestRectangleArea([]) == 0

def test_largestRectangleArea_single_height():
    """Test the largestRectangleArea function with a single height."""
    solution = Solution()
    assert solution.largestRectangleArea([1]) == 1

def test_largestRectangleArea_two_heights():
    """Test the largestRectangleArea function with two heights."""
    solution = Solution()
    assert solution.largestRectangleArea([1, 2]) == 2

def test_largestRectangleArea_two_heights_with_space():
    """Test the largestRectangleArea function with two heights and space."""
    solution = Solution()
    assert solution.largestRectangleArea([1, 0, 2]) == 2

def test_maximalRectangle_empty_matrix():
    """Test the maximalRectangle function with an empty matrix."""
    solution = Solution()
    assert solution.maximalRectangle([]) == 0

def test_maximalRectangle_single_row():
    """Test the maximalRectangle function with a single row."""
    solution = Solution()
    assert solution.maximalRectangle([[1]]) == 1

def test_maximalRectangle_single_column():
    """Test the maximalRectangle function with a single column."""
    solution = Solution()
    assert solution.maximalRectangle([[1, 0], [0, 1]]) == 4

def test_maximalRectangle_two_rows_two_cols():
    """Test the maximalRectangle function with two rows and two columns."""
    solution = Solution()
    assert solution.maximalRectangle([[1, 0], [1, 0]]) == 4

def test_maximalRectangle_full_matrix():
    """Test the maximalRectangle function with a full matrix."""
    solution = Solution()
    assert solution.maximalRectangle([[1, 1], [1, 1]]) == 4

def test_maximalRectangle_largest_rectangle():
    """Test the maximalRectangle function with a matrix with a larger rectangle."""
    solution = Solution()
    assert solution.maximalRectangle([[1, 1, 1], [1, 1, 0], [1, 1, 1]]) == 9