from unique_paths import Solution

def test_uniquePaths_m3n7():
    """Test case for m=3, n=7 with expected output 28."""
    solution = Solution()
    assert solution.uniquePaths(3, 7) == 28

def test_uniquePaths_m3n2():
    """Test case for m=3, n=2 with expected output 3."""
    solution = Solution()
    assert solution.uniquePaths(3, 2) == 3

def test_uniquePaths_m1n1():
    """Test case for m=1, n=1 with expected output 1."""
    solution = Solution()
    assert solution.uniquePaths(1, 1) == 1

def test_uniquePaths_m100n100():
    """Test case for m=100, n=100 to test the upper limit."""
    solution = Solution()
    assert solution.uniquePaths(100, 100) == 28237530

def test_uniquePaths_m1n100():
    """Test case for m=1, n=100 to test edge case where only right moves are possible."""
    solution = Solution()
    assert solution.uniquePaths(1, 100) == 1

def test_uniquePaths_m100n1():
    """Test case for m=100, n=1 to test edge case where only down moves are possible."""
    solution = Solution()
    assert solution.uniquePaths(100, 1) == 1