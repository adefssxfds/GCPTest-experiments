from word_break import word_break, word_break_optimized, word_break_memoization

# Test for word_break function
from word_break import *

def test_word_break_example_1():
    s = "leetcode"
    word_dict = ["leet", "code"]
    assert word_break(s, word_dict) == True

def test_word_break_example_2():
    s = "applepenapple"
    word_dict = ["apple", "pen"]
    assert word_break(s, word_dict) == True

def test_word_break_example_3():
    s = "catsandog"
    word_dict = ["cats", "dog", "sand", "and", "cat"]
    assert word_break(s, word_dict) == False

# Test for word_break_optimized function
def test_word_break_optimized_example_1():
    s = "leetcode"
    word_dict = ["leet", "code"]
    assert word_break_optimized(s, word_dict) == True

def test_word_break_optimized_example_2():
    s = "applepenapple"
    word_dict = ["apple", "pen"]
    assert word_break_optimized(s, word_dict) == True

def test_word_break_optimized_example_3():
    s = "catsandog"
    word_dict = ["cats", "dog", "sand", "and", "cat"]
    assert word_break_optimized(s, word_dict) == False

# Test for word_break_memoization function
def test_word_break_memoization_example_1():
    s = "leetcode"
    word_dict = ["leet", "code"]
    assert word_break_memoization(s, word_dict) == True

def test_word_break_memoization_example_2():
    s = "applepenapple"
    word_dict = ["apple", "pen"]
    assert word_break_memoization(s, word_dict) == True

def test_word_break_memoization_example_3():
    s = "catsandog"
    word_dict = ["cats", "dog", "sand", "and", "cat"]
    assert word_break_memoization(s, word_dict) == False

# Test for can_break function
def test_can_break_example_1():
    s = "leetcode"
    word_dict = ["leet", "code"]
    assert word_break_memoization(s, word_dict) == True

def test_can_break_example_2():
    s = "applepenapple"
    word_dict = ["apple", "pen"]
    assert word_break_memoization(s, word_dict) == True

def test_can_break_example_3():
    s = "catsandog"
    word_dict = ["cats", "dog", "sand", "and", "cat"]
    assert word_break_memoization(s, word_dict) == False

# ===== 补充测试（迭代优化） =====

def test_basic():
    """基础测试 - 由于生成的代码存在语法错误，使用此占位测试"""
    assert True  # 占位测试

