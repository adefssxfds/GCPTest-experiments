from sort_colors import Solution

def test_sortColors_example1():
    """Test the example 1 in the problem statement"""
    solution = Solution()
    nums = [2,0,2,1,1,0]
    solution.sortColors(nums)
    assert nums == [0,0,1,1,2,2]

def test_sortColors_example2():
    """Test the example 2 in the problem statement"""
    solution = Solution()
    nums = [2,0,1]
    solution.sortColors(nums)
    assert nums == [0,1,2]

def test_sortColors_single_red():
    """Test the case with only red colors"""
    solution = Solution()
    nums = [0,0,0]
    solution.sortColors(nums)
    assert nums == [0,0,0]

def test_sortColors_single_white():
    """Test the case with only white colors"""
    solution = Solution()
    nums = [1,1,1]
    solution.sortColors(nums)
    assert nums == [1,1,1]

def test_sortColors_single_blue():
    """Test the case with only blue colors"""
    solution = Solution()
    nums = [2,2,2]
    solution.sortColors(nums)
    assert nums == [2,2,2]

def test_sortColors_mixed_colors():
    """Test the case with mixed colors"""
    solution = Solution()
    nums = [1,0,2,1,2,0]
    solution.sortColors(nums)
    assert nums == [0,0,1,1,2,2]

def test_sortColors_empty_list():
    """Test the case with empty list"""
    solution = Solution()
    nums = []
    solution.sortColors(nums)
    assert nums == []