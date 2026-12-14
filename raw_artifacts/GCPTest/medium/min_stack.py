from typing import List, Optional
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
