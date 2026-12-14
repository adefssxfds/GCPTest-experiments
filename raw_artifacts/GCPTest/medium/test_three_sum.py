from three_sum import Solution

def test_threeSum_example1():
    """Test threeSum with example 1 input and expected output"""
    solution = Solution()
    nums = [-1, 0, 1, 2, -1, -4]
    expected_output = [[-1, -1, 2], [-1, 0, 1]]
    assert set(tuple(x) for x in solution.threeSum(nums)) == set(tuple(x) for x in expected_output)

def test_threeSum_example2():
    """Test threeSum with example 2 input and expected output"""
    solution = Solution()
    nums = [0, 1, 1]
    expected_output = []
    assert set(tuple(x) for x in solution.threeSum(nums)) == set(tuple(x) for x in expected_output)

def test_threeSum_example3():
    """Test threeSum with example 3 input and expected output"""
    solution = Solution()
    nums = [0, 0, 0]
    expected_output = [[0, 0, 0]]
    assert set(tuple(x) for x in solution.threeSum(nums)) == set(tuple(x) for x in expected_output)

def test_threeSum_empty_list():
    """Test threeSum with empty list input and expected output"""
    solution = Solution()
    nums = []
    expected_output = []
    assert set(tuple(x) for x in solution.threeSum(nums)) == set(tuple(x) for x in expected_output)

def test_threeSum_single_element():
    """Test threeSum with single element list input and expected output"""
    solution = Solution()
    nums = [1]
    expected_output = []
    assert set(tuple(x) for x in solution.threeSum(nums)) == set(tuple(x) for x in expected_output)

def test_threeSum_all_same_elements():
    """Test threeSum with all elements the same input and expected output"""
    solution = Solution()
    nums = [2, 2, 2]
    expected_output = [[2, 2, 2]]
    assert set(tuple(x) for x in solution.threeSum(nums)) == set(tuple(x) for x in expected_output)

