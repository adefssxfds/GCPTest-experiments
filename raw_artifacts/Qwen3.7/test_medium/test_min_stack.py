import unittest
from typing import List, Optional


# ==================== 你的三种实现 ====================

class MinStack:
    def __init__(self):
        self.stack: List[int] = []
        self.min_stack: List[int] = []
    
    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self) -> None:
        if not self.stack:
            return
        
        popped = self.stack.pop()
        
        if self.min_stack and popped == self.min_stack[-1]:
            self.min_stack.pop()
    
    def top(self) -> int:
        if self.stack:
            return self.stack[-1]
        raise ValueError("Stack is empty")
    
    def getMin(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
        raise ValueError("Stack is empty")


class MinStackOptimized:
    def __init__(self):
        """Initialize the optimized stack."""
        self.stack: List[int] = []
        self.min_val: Optional[int] = None
    
    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(val)
            self.min_val = val
        else:
            if val < self.min_val:
                self.stack.append(2 * val - self.min_val)
                self.min_val = val
            else:
                self.stack.append(val)
    
    def pop(self) -> None:
        if not self.stack:
            return
        
        top = self.stack.pop()
        
        if self.min_val is not None and top < self.min_val:
            self.min_val = 2 * self.min_val - top
        
        if not self.stack:
            self.min_val = None
    
    def top(self) -> int:
        if not self.stack:
            raise ValueError("Stack is empty")
        
        top = self.stack[-1]
        
        if self.min_val is not None and top < self.min_val:
            return self.min_val
        
        return top
    
    def getMin(self) -> int:
        if self.min_val is None:
            raise ValueError("Stack is empty")
        
        return self.min_val


class MinStackTuples:
    def __init__(self):
        self.stack: List[tuple[int, int]] = []
    
    def push(self, val: int) -> None:
        current_min = val
        if self.stack:
            current_min = min(val, self.stack[-1][1])
        
        self.stack.append((val, current_min))
    
    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
    
    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]
        raise ValueError("Stack is empty")
    
    def getMin(self) -> int:
        if self.stack:
            return self.stack[-1][1]
        raise ValueError("Stack is empty")


# ==================== 测试代码 ====================

class TestMinStack(unittest.TestCase):
    
    def run_common_tests(self, stack_class):
        """对任意 MinStack 实现运行通用测试"""
        
        # 测试1: 题目示例
        min_stack = stack_class()
        min_stack.push(-2)
        min_stack.push(0)
        min_stack.push(-3)
        self.assertEqual(min_stack.getMin(), -3)
        min_stack.pop()
        self.assertEqual(min_stack.top(), 0)
        self.assertEqual(min_stack.getMin(), -2)
        
        # 测试2: 连续 push 和 pop
        stack = stack_class()
        stack.push(5)
        stack.push(3)
        stack.push(7)
        self.assertEqual(stack.top(), 7)
        self.assertEqual(stack.getMin(), 3)
        stack.pop()
        self.assertEqual(stack.top(), 3)
        self.assertEqual(stack.getMin(), 3)
        stack.pop()
        self.assertEqual(stack.getMin(), 5)
        
        # 测试3: 重复最小值
        stack = stack_class()
        stack.push(3)
        stack.push(3)
        stack.push(3)
        self.assertEqual(stack.getMin(), 3)
        stack.pop()
        self.assertEqual(stack.getMin(), 3)
        stack.pop()
        self.assertEqual(stack.getMin(), 3)
        stack.pop()
        
        # 测试4: 负数测试
        stack = stack_class()
        stack.push(-1)
        stack.push(-2)
        stack.push(-3)
        self.assertEqual(stack.getMin(), -3)
        stack.pop()
        self.assertEqual(stack.getMin(), -2)
        
        # 测试5: 混合正负数
        stack = stack_class()
        stack.push(10)
        stack.push(-10)
        stack.push(5)
        self.assertEqual(stack.getMin(), -10)
        stack.push(-20)
        self.assertEqual(stack.getMin(), -20)
        stack.pop()
        self.assertEqual(stack.getMin(), -10)
    
    def test_min_stack_two_stacks(self):
        """测试双栈实现"""
        self.run_common_tests(MinStack)
    
    def test_min_stack_optimized(self):
        """测试优化单栈实现"""
        self.run_common_tests(MinStackOptimized)
    
    def test_min_stack_tuples(self):
        """测试元组栈实现"""
        self.run_common_tests(MinStackTuples)
    
    def test_empty_stack_exceptions(self):
        """测试空栈异常（可选，根据题目约束可不测试）"""
        # 题目说明 pop/top/getMin 总是在非空栈上调用，这里仅作额外验证
        stack = MinStack()
        stack.push(1)
        stack.pop()
        with self.assertRaises(ValueError):
            stack.top()
        with self.assertRaises(ValueError):
            stack.getMin()


# ==================== 简单运行测试 ====================

def run_simple_demo():
    """简单演示三种实现的运行效果"""
    print("=" * 50)
    print("MinStack 测试演示")
    print("=" * 50)
    
    implementations = [
        ("双栈实现 (MinStack)", MinStack),
        ("优化单栈实现 (MinStackOptimized)", MinStackOptimized),
        ("元组栈实现 (MinStackTuples)", MinStackTuples),
    ]
    
    for name, cls in implementations:
        print(f"\n{name}:")
        stack = cls()
        operations = ["push(-2)", "push(0)", "push(-3)", "getMin()", "pop()", "top()", "getMin()"]
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        print(f"  getMin() -> {stack.getMin()}")  # -3
        stack.pop()
        print(f"  top() -> {stack.top()}")        # 0
        print(f"  getMin() -> {stack.getMin()}")  # -2


if __name__ == "__main__":
    # 运行简单演示
    run_simple_demo()
    
    # 运行单元测试
    print("\n" + "=" * 50)
    print("运行单元测试...")
    print("=" * 50)
    unittest.main(verbosity=2)