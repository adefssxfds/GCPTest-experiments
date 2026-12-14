from rotate_image import Solution

def test_rotate_example1():
    """Test rotation of a 3x3 matrix as per example 1"""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    solution = Solution()
    solution.rotate(matrix)
    assert matrix == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

def test_rotate_example2():
    """Test rotation of a 4x4 matrix as per example 2"""
    matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    solution = Solution()
    solution.rotate(matrix)
    assert matrix == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]

def test_rotate_odd_size_matrix():
    """Test rotation of a matrix with an odd size"""
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
    solution = Solution()
    solution.rotate(matrix)
    expected = [[10, 4, 1, 7], [11, 5, 2, 8], [12, 6, 3, 9]]
    assert matrix == expected

def test_rotate_matrix_with_negative_numbers():
    """Test rotation of a matrix with negative numbers"""
    matrix = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
    solution = Solution()
    solution.rotate(matrix)
    expected = [[-7, -4, -1], [-8, -5, -2], [-9, -6, -3]]
    assert matrix == expected

def test_rotate_matrix_with_zero():
    """Test rotation of a matrix with zero"""
    matrix = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    solution = Solution()
    solution.rotate(matrix)
    assert matrix == [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

