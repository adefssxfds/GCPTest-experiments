
from typing import List


def convert(s: str, num_rows: int) -> str:

    if num_rows == 1 or num_rows >= len(s):
        return s
    
    rows: List[str] = [''] * num_rows
    
    current_row = 0
    going_down = True
    for char in s:
        rows[current_row] += char
        
        if current_row == 0:
            going_down = True
        elif current_row == num_rows - 1:
            going_down = False
        if going_down:
            current_row += 1
        else:
            current_row -= 1
    
    return ''.join(rows)


def convert_mathematical(s: str, num_rows: int) -> str:
    if num_rows == 1 or num_rows >= len(s):
        return s
    
    result = []
    cycle_len = 2 * num_rows - 2
    
    for row in range(num_rows):
        for i in range(row, len(s), cycle_len):
            result.append(s[i])
            if row != 0 and row != num_rows - 1:
                diagonal_index = i + cycle_len - 2 * row
                if diagonal_index < len(s):
                    result.append(s[diagonal_index])
    
    return ''.join(result)


def convert_optimized(s: str, num_rows: int) -> str:
    if not s or num_rows <= 0:
        return ""
    if num_rows == 1:
        return s
    if len(s) <= num_rows:
        return s
    rows: List[List[str]] = [[] for _ in range(min(num_rows, len(s)))]
    
    current_row = 0
    direction = 1  # 1 for down, -1 for up
    
    for char in s:
        rows[current_row].append(char)
        
        if current_row == 0:
            direction = 1
        elif current_row == num_rows - 1:
            direction = -1
        
        current_row += direction
    return ''.join(''.join(row) for row in rows)
