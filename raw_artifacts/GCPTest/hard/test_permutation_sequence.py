from permutation_sequence import Solution

from permutation_sequence import *

def test_getPermutation_n3_k1():
    solution = Solution()
    assert solution.getPermutation(3, 1) == "123"

def test_getPermutation_n3_k2():
    solution = Solution()
    assert solution.getPermutation(3, 2) == "132"

def test_getPermutation_n3_k6():
    solution = Solution()
    assert solution.getPermutation(3, 6) == "321"

def test_getPermutation_n4_k9():
    solution = Solution()
    # 4! = 24，第9个排列
    assert solution.getPermutation(4, 9) == "2314"

def test_getPermutation_n1_k1():
    solution = Solution()
    assert solution.getPermutation(1, 1) == "1"

def test_getPermutation_n2_k2():
    solution = Solution()
    assert solution.getPermutation(2, 2) == "21"

def test_getPermutation_n4_k24():
    solution = Solution()
    assert solution.getPermutation(4, 24) == "4321"
