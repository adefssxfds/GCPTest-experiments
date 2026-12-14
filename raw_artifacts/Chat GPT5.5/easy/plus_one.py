from typing import List
def plus_one(digits: List[int]) -> List[int]:
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


def plus_one_alternative(digits: List[int]) -> List[int]:
    carry = 1
    result = digits[:]
    
    for i in range(len(result) - 1, -1, -1):
        total = result[i] + carry
        result[i] = total % 10
        carry = total // 10
        
        if carry == 0:
            break
    
    if carry > 0:
        return [carry] + result
    
    return result


def plus_one_string_conversion(digits: List[int]) -> List[int]:
    num = int(''.join(map(str, digits)))
    num += 1
    return [int(d) for d in str(num)]
