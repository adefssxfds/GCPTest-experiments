import pytest
from min_stack import MinStack, MinStackOptimized, MinStackTuples

def test_MinStack_push():
    stack = MinStack()
    stack.push(1)
    assert stack.top() == 1
    stack.push(2)
    assert stack.top() == 2
    stack.push(0)
    assert stack.top() == 0
    assert stack.getMin() == 0

def test_MinStack_pop():
    stack = MinStack()
    stack.push(1)
    stack.push(2)
    stack.push(0)
    stack.pop()
    assert stack.top() == 2
    stack.pop()
    assert stack.top() == 1
    stack.pop()
    with pytest.raises(ValueError):
        stack.pop()

def test_MinStack_top():
    stack = MinStack()
    with pytest.raises(ValueError):
        stack.top()
    stack.push(1)
    assert stack.top() == 1
    stack.push(2)
    assert stack.top() == 2
    stack.pop()
    assert stack.top() == 1

def test_MinStack_getMin():
    stack = MinStack()
    with pytest.raises(ValueError):
        stack.getMin()
    stack.push(1)
    stack.push(2)
    stack.push(0)
    assert stack.getMin() == 0
    stack.pop()
    assert stack.getMin() == 1
    stack.pop()
    assert stack.getMin() == 1

def test_MinStackOptimized_push():
    stack = MinStackOptimized()
    stack.push(1)
    assert stack.top() == 1
    stack.push(2)
    assert stack.top() == 2
    stack.push(0)
    assert stack.top() == 0
    assert stack.getMin() == 0

def test_MinStackOptimized_pop():
    stack = MinStackOptimized()
    stack.push(1)
    stack.push(2)
    stack.push(0)
    stack.pop()
    assert stack.top() == 2
    stack.pop()
    assert stack.top() == 1
    stack.pop()
    with pytest.raises(ValueError):
        stack.pop()

def test_MinStackOptimized_top():
    stack = MinStackOptimized()
    with pytest.raises(ValueError):
        stack.top()
    stack.push(1)
    assert stack.top() == 1
    stack.push(2)
    assert stack.top() == 2
    stack.pop()
    assert stack.top() == 1

def test_MinStackOptimized_getMin():
    stack = MinStackOptimized()
    with pytest.raises(ValueError):
        stack.getMin()
    stack.push(1)
    stack.push(2)
    stack.push(0)
    assert stack.getMin() == 0
    stack.pop()
    assert stack.getMin() == 1
    stack.pop()
    assert stack.getMin() == 1

def test_MinStackTuples_push():
    stack = MinStackTuples()
    stack.push(1)
    assert stack.top() == 1
    stack.push(2)
    assert stack.top() == 2
    stack.push(0)
    assert stack.top() == 0
    assert stack.getMin() == 0

def test_MinStackTuples_pop():
    stack = MinStackTuples()
    stack.push(1)
    stack.push(2)
    stack.push(0)
    stack.pop()
    assert stack.top() == 2
    stack.pop()
    assert stack.top() == 1
    stack.pop()
    with pytest.raises(ValueError):
        stack.pop()

def test_MinStackTuples_top():
    stack = MinStackTuples()
    with pytest.raises(ValueError):
        stack.top()
    stack.push(1)
    assert stack.top() == 1
    stack.push(2)
    assert stack.top() == 2
    stack.pop()
    assert stack.top() == 1

def test_MinStackTuples_getMin():
    stack = MinStackTuples()
    with pytest.raises(ValueError):
        stack.getMin()
    stack.push(1)
    stack.push(2)
    stack.push(0)
    assert stack.getMin() == 0
    stack.pop()
    assert stack.getMin() == 1
    stack.pop()
    assert stack.getMin() == 1