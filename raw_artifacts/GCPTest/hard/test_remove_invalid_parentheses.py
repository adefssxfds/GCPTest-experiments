import pytest
from remove_invalid_parentheses import Solution

def test_removeInvalidParentheses_example1():
    sol = Solution()
    s = "()())()"
    result = sol.removeInvalidParentheses(s)
    assert sorted(result) == sorted(["(())()", "()()()"])

def test_removeInvalidParentheses_example2():
    sol = Solution()
    s = "(a)())()"
    result = sol.removeInvalidParentheses(s)
    assert sorted(result) == sorted(["(a())()", "(a)()()"])

def test_removeInvalidParentheses_example3():
    sol = Solution()
    s = ")("
    result = sol.removeInvalidParentheses(s)
    assert result == [""]

def test_removeInvalidParentheses_empty():
    sol = Solution()
    s = ""
    result = sol.removeInvalidParentheses(s)
    assert result == [""]

def test_removeInvalidParentheses_valid():
    sol = Solution()
    s = "(a)(b)(c)"
    result = sol.removeInvalidParentheses(s)
    assert result == ["(a)(b)(c)"]

def test_removeInvalidParentheses_all_invalid():
    sol = Solution()
    s = "))(("
    result = sol.removeInvalidParentheses(s)
    assert result == [""]