from sqrtx import my_sqrt, my_sqrt_newton

# Test for my_sqrt function
def test_my_sqrt_example_1():
    """Test the square root function for x = 4."""
    assert my_sqrt(4) == 2

def test_my_sqrt_example_2():
    """Test the square root function for x = 8."""
    assert my_sqrt(8) == 2

def test_my_sqrt_zero():
    """Test the square root function for x = 0."""
    assert my_sqrt(0) == 0

def test_my_sqrt_negative():
    """Test the square root function for a negative x."""
    assert my_sqrt(-1) == 0

def test_my_sqrt_large_number():
    """Test the square root function for a large x."""
    assert my_sqrt(2147483647) == 46340

# Test for my_sqrt_newton function
def test_my_sqrt_newton_example_1():
    """Test the square root function for x = 4."""
    assert my_sqrt_newton(4) == 2

def test_my_sqrt_newton_example_2():
    """Test the square root function for x = 8."""
    assert my_sqrt_newton(8) == 2

def test_my_sqrt_newton_zero():
    """Test the square root function for x = 0."""
    assert my_sqrt_newton(0) == 0

def test_my_sqrt_newton_negative():
    """Test the square root function for a negative x."""
    assert my_sqrt_newton(-1) == 0

def test_my_sqrt_newton_large_number():
    """Test the square root function for a large x."""
    assert my_sqrt_newton(2147483647) == 46340