from longest_increasing_path_matrix import Solution

def test_longestIncreasingPath_single_row():
    matrix = [[1]]
    sol = Solution()
    assert sol.longestIncreasingPath(matrix) == 1

def test_longestIncreasingPath_single_column():
    matrix = [[1, 2, 3]]
    sol = Solution()
    assert sol.longestIncreasingPath(matrix) == 3

def test_longestIncreasingPath_multiple_rows():
    matrix = [[9, 9, 4],
              [6, 6, 8],
              [2, 1, 1]]
    sol = Solution()
    assert sol.longestIncreasingPath(matrix) == 4

def test_longestIncreasingPath_no_increasing_path():
    matrix = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]]
    sol = Solution()
    assert sol.longestIncreasingPath(matrix) == 1

def test_dfs_single_element():
    matrix = [[1]]
    sol = Solution()
    dp = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
    assert sol.dfs(matrix, dp, 0, 0) == 1

def test_dfs_multiple_elements():
    matrix = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]]
    sol = Solution()
    dp = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
    assert sol.dfs(matrix, dp, 0, 0) == 1

def test_dfs_no_increasing_path():
    matrix = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]]
    sol = Solution()
    dp = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
    assert sol.dfs(matrix, dp, 0, 0) == 1

