from typing import Dict
def is_valid(s: str) -> bool:
    if not s:
        return True
    stack = []

    bracket_map: Dict[str, str] = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    
    for char in s:
        if char in bracket_map:
            if not stack or stack.pop() != bracket_map[char]:
                return False
        else:  
            stack.append(char)

    return len(stack) == 0


def is_valid_optimized(s: str) -> bool:
    if len(s) % 2 == 1:
        return False
    
    stack = []
    pairs = {'(': ')', '{': '}', '[': ']'}
    
    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        else:  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False
    
    return len(stack) == 0


def is_valid_counter(s: str) -> bool:
    counter = 0
    
    for char in s:
        if char == '(':
            counter += 1
        elif char == ')':
            counter -= 1
            if counter < 0:
                return False
    
    return counter == 0
