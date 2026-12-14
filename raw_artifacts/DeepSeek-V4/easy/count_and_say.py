def count_and_say(n: int) -> str:
    if n == 1:
        return "1"
    
    num = "1"
    
    for count_iter in range(1, n):
        index_i, index_j = 0, 0
        count, new_num = 0, ""
        
        while index_j < len(num):
            if num[index_i] != num[index_j]:
                new_num += str(count) + str(num[index_i])
                count = 0
                index_i = index_j
            else:
                count += 1
                index_j += 1
        
        if count > 0:
            new_num += str(count) + str(num[index_i])
        
        num = new_num
    
    return num


def count_and_say_cleaner(n: int) -> str:
    if n == 1:
        return "1"
    
    result = "1"
    
    for _ in range(n - 1):
        new_result = ""
        i = 0
        
        while i < len(result):
            char = result[i]
            count = 1
            
            # Count consecutive identical characters
            while i + count < len(result) and result[i + count] == char:
                count += 1
            
            new_result += str(count) + char
            i += count
        
        result = new_result
    
    return result