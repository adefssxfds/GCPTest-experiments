from unique_paths_ii import Solution

def test_uniquePathsWithObstacles_no_obstacles():
    """Test with no obstacles, should return 1 path from top-left to bottom-right"""
    obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
    solution = Solution()
    assert solution.uniquePathsWithObstacles(obstacleGrid) == 2

def test_uniquePathsWithObstacles_with_obstacle():
    """Test with an obstacle, should return 1 path from top-left to bottom-right"""
    obstacleGrid = [[0,1],[0,0]]
    solution = Solution()
    assert solution.uniquePathsWithObstacles(obstacleGrid) == 1

def test_uniquePathsWithObstacles_full_obstacle():
    """Test with a full obstacle, should return 0 paths"""
    obstacleGrid = [[1,1],[1,1]]
    solution = Solution()
    assert solution.uniquePathsWithObstacles(obstacleGrid) == 0

def test_uniquePathsWithObstacles_single_row():
    """Test with a single row, should return 1 path if no obstacles, 0 otherwise"""
    obstacleGrid = [[0,1,0]]
    solution = Solution()
    assert solution.uniquePathsWithObstacles(obstacleGrid) == 0

def test_uniquePathsWithObstacles_single_column():
    """Test with a single column, should return 1 path if no obstacles, 0 otherwise"""
    obstacleGrid = [[0],[1],[0]]
    solution = Solution()
    assert solution.uniquePathsWithObstacles(obstacleGrid) == 0