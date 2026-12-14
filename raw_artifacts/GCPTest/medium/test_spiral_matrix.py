from spiral_matrix import Solution

def test_spiralOrder_example1():
    """Test the spiralOrder function with example 1 input"""
    matrix = [[1,2,3],[4,5,6],[7,8,9]]
    expected = [1,2,3,6,9,8,7,4,5]
    solution = Solution()
    result = solution.spiralOrder(matrix)
    assert result == expected

def test_spiralOrder_example2():
    """Test the spiralOrder function with example 2 input"""
    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
    expected = [1,2,3,4,8,12,11,10,9,5,6,7]
    solution = Solution()
    result = solution.spiralOrder(matrix)
    assert result == expected

def test_spiralOrder_empty_matrix():
    """Test the spiralOrder function with an empty matrix"""
    matrix = []
    expected = []
    solution = Solution()
    result = solution.spiralOrder(matrix)
    assert result == expected

def test_spiralOrder_single_row():
    """Test the spiralOrder function with a single row matrix"""
    matrix = [[1,2,3]]
    expected = [1,2,3]
    solution = Solution()
    result = solution.spiralOrder(matrix)
    assert result == expected

def test_spiralOrder_single_column():
    """Test the spiralOrder function with a single column matrix"""
    matrix = [[1],[2],[3]]
    expected = [1,2,3]
    solution = Solution()
    result = solution.spiralOrder(matrix)
    assert result == expected