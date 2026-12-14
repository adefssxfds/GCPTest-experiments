from trapping_rain_water import Solution

def test_trap_empty_input():
    solution = Solution()
    assert solution.trap([]) == 0

def test_trap_example1():
    solution = Solution()
    assert solution.trap([0,1,0,2,1,0,1,3,2,1,2,1]) == 6

def test_trap_example2():
    solution = Solution()
    assert solution.trap([4,2,0,3,2,5]) == 9

def test_trap_single_element():
    solution = Solution()
    assert solution.trap([1]) == 0

def test_trap_all_zeros():
    solution = Solution()
    assert solution.trap([0,0,0,0,0]) == 0

def test_trap_max_height():
    solution = Solution()
    assert solution.trap([5,5,5,5,5]) == 0

def test_trap_all_same_height():
    solution = Solution()
    assert solution.trap([1,1,1,1,1]) == 0

def test_trap_alternating_heights():
    solution = Solution()
    assert solution.trap([1,2,1,2,1]) == 3