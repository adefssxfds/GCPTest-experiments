from minimum_path_sum import Solution

def test_minPathSum_example1():
    grid = [[1,3,1],[1,5,1],[4,2,1]]
    solution = Solution()
    assert solution.minPathSum(grid) == 7

def test_minPathSum_example2():
    grid = [[1,2,3],[4,5,6]]
    solution = Solution()
    assert solution.minPathSum(grid) == 12

def test_minPathSum_empty_grid():
    grid = []
    solution = Solution()
    assert solution.minPathSum(grid) == 0

def test_minPathSum_single_row():
    grid = [[1,2,3]]
    solution = Solution()
    assert solution.minPathSum(grid) == 6

def test_minPathSum_single_column():
    grid = [[1],[2],[3]]
    solution = Solution()
    assert solution.minPathSum(grid) == 6

def test_minPathSum_all_zeros():
    grid = [[0,0,0],[0,0,0],[0,0,0]]
    solution = Solution()
    assert solution.minPathSum(grid) == 0

def test_minPathSum_all_ones():
    grid = [[1,1,1],[1,1,1],[1,1,1]]
    solution = Solution()
    assert solution.minPathSum(grid) == 9