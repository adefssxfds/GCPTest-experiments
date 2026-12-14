from typing import List
def generate(num_rows: int) -> List[List[int]]:
    if num_rows <= 0:
        return []
    
    triangle = []
    
    for row_num in range(num_rows):
        row = [0] * (row_num + 1)
        row[0] = row[-1] = 1

        for col in range(1, row_num):
            row[col] = triangle[row_num - 1][col - 1] + triangle[row_num - 1][col]
        
        triangle.append(row)
    
    return triangle


def generate_optimized(num_rows: int) -> List[List[int]]:
    triangle = []
    
    for i in range(num_rows):
        if i == 0:
            triangle.append([1])
        else:
            prev_row = triangle[i - 1]
            new_row = [1]  # First element is always 1
            
            # Add adjacent elements from previous row
            for j in range(1, i):
                new_row.append(prev_row[j - 1] + prev_row[j])
            
            new_row.append(1)  # Last element is always 1
            triangle.append(new_row)
    
    return triangle


def generate_mathematical(num_rows: int) -> List[List[int]]:
    triangle = []
    
    for n in range(num_rows):
        row = []
        for k in range(n + 1):
            if k == 0 or k == n:
                val = 1
            else:
                val = 1
                for i in range(min(k, n - k)):
                    val = val * (n - i) // (i + 1)
            row.append(val)
        triangle.append(row)
    
    return triangle
