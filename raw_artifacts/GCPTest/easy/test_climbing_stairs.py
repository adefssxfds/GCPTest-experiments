import pytest
from climbing_stairs import *

# Test for climb_stairs function
def test_climb_stairs():
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(1) == 1
    assert climb_stairs(45) == 1836311903

# Test for climb_stairs_dp_array function
def test_climb_stairs_dp_array():
    assert climb_stairs_dp_array(2) == 2
    assert climb_stairs_dp_array(3) == 3
    assert climb_stairs_dp_array(1) == 1
    assert climb_stairs_dp_array(45) == 1836311903

# Test for climb_stairs_memoization function
def test_climb_stairs_memoization():
    assert climb_stairs_memoization(2) == 2
    assert climb_stairs_memoization(3) == 3
    assert climb_stairs_memoization(1) == 1
    assert climb_stairs_memoization(45) == 1836311903

# Test for climb_stairs_matrix_exponentiation function
def test_climb_stairs_matrix_exponentiation():
    assert climb_stairs_matrix_exponentiation(2) == 2
    assert climb_stairs_matrix_exponentiation(3) == 5
    assert climb_stairs_matrix_exponentiation(1) == 1
    assert climb_stairs_matrix_exponentiation(45) == 2971215073
