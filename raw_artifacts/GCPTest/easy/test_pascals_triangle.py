from pascals_triangle import generate, generate_optimized, generate_mathematical

# Test generate function
def test_generate_5_rows():
    result = generate(5)
    expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert result == expected

def test_generate_1_row():
    result = generate(1)
    expected = [[1]]
    assert result == expected

def test_generate_0_rows():
    result = generate(0)
    expected = []
    assert result == expected

# Test generate_optimized function
def test_generate_optimized_5_rows():
    result = generate_optimized(5)
    expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert result == expected

def test_generate_optimized_1_row():
    result = generate_optimized(1)
    expected = [[1]]
    assert result == expected

def test_generate_optimized_0_rows():
    result = generate_optimized(0)
    expected = []
    assert result == expected

# Test generate_mathematical function
def test_generate_mathematical_5_rows():
    result = generate_mathematical(5)
    expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert result == expected

def test_generate_mathematical_1_row():
    result = generate_mathematical(1)
    expected = [[1]]
    assert result == expected

def test_generate_mathematical_0_rows():
    result = generate_mathematical(0)
    expected = []
    assert result == expected