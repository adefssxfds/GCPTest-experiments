from three_sum_closest import Solution

def test_threeSumClosest_example1():
    solution = Solution()
    nums = [-1, 2, 1, -4]
    target = 1
    result = solution.threeSumClosest(nums, target)
    assert result == 2, f"Expected 2, got {result}"

def test_threeSumClosest_example2():
    solution = Solution()
    nums = [0, 0, 0]
    target = 1
    result = solution.threeSumClosest(nums, target)
    assert result == 0, f"Expected 0, got {result}"

def test_threeSumClosest_negative_numbers():
    solution = Solution()
    nums = [-100, 100, 0, 1000, -1000]
    target = -1500
    result = solution.threeSumClosest(nums, target)
    assert result == -1100, f"Expected -1100, got {result}"

def test_threeSumClosest_exact_match():
    solution = Solution()
    nums = [1, 2, 3, 4]
    target = 6
    result = solution.threeSumClosest(nums, target)
    # 1+2+3=6 正好等于target
    assert result == 6, f"Expected 6, got {result}"

def test_threeSumClosest_boundary_conditions():
    solution = Solution()
    nums = [1, 2, 3, 4, 5]
    target = 10
    result = solution.threeSumClosest(nums, target)
    # 2+3+5=10 正好等于target
    assert result == 10, f"Expected 10, got {result}"

def test_threeSumClosest_multiple_elements():
    solution = Solution()
    nums = [1, 2, 3, 4, 5]
    target = 9
    result = solution.threeSumClosest(nums, target)
    assert result == 9, f"Expected 9, got {result}"

def test_threeSumClosest_all_same_elements():
    solution = Solution()
    nums = [2, 2, 2, 2]
    target = 8
    result = solution.threeSumClosest(nums, target)
    assert result == 6, f"Expected 6, got {result}"

def test_threeSumClosest_large_numbers():
    solution = Solution()
    nums = [100, 200, 300, 400]
    target = 1100
    result = solution.threeSumClosest(nums, target)
    assert result == 900, f"Expected 900, got {result}"

def test_threeSumClosest_negative_target():
    solution = Solution()
    nums = [-1, 2, 1, -4]
    target = -5
    result = solution.threeSumClosest(nums, target)
    assert result == -4, f"Expected -4, got {result}"

def test_threeSumClosest_zero_target():
    solution = Solution()
    nums = [1, 1, 1, 0]
    target = 0
    result = solution.threeSumClosest(nums, target)

    assert result == 2, f"Expected 2, got {result}"

def test_threeSumClosest_duplicates():
    solution = Solution()
    nums = [-1, 0, 1, 2, -1, -4]
    target = 0
    result = solution.threeSumClosest(nums, target)
    assert result == 0, f"Expected 0, got {result}"

def test_threeSumClosest_sorted_input():
    solution = Solution()
    nums = [-4, -1, -1, 0, 1, 2]
    target = 0
    result = solution.threeSumClosest(nums, target)
    assert result == 0, f"Expected 0, got {result}"