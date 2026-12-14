from typing import Dict
def roman_to_int(s: str) -> int:
    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    result = 0
    i = 0
    
    while i < len(s):
        if i + 1 < len(s) and roman_values[s[i]] < roman_values[s[i + 1]]:
            result += roman_values[s[i + 1]] - roman_values[s[i]]
            i += 2
        else:
            result += roman_values[s[i]]
            i += 1
    
    return result


def roman_to_int_with_pairs(s: str) -> int:
    single_chars = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    subtraction_pairs = {
        'IV': 4, 'IX': 9,
        'XL': 40, 'XC': 90,
        'CD': 400, 'CM': 900
    }
    
    result = 0
    i = 0
    
    while i < len(s):
        if i + 1 < len(s) and s[i:i+2] in subtraction_pairs:
            result += subtraction_pairs[s[i:i+2]]
            i += 2
        else:
            result += single_chars[s[i]]
            i += 1
    
    return result


def roman_to_int_reverse(s: str) -> int:
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    result = 0
    prev_value = 0
    for i in range(len(s) - 1, -1, -1):
        current_value = roman_values[s[i]]
        
        if current_value < prev_value:
            result -= current_value
        else:
            result += current_value
        
        prev_value = current_value
    
    return result


def roman_to_int_sum_and_subtract(s: str) -> int:
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    total = sum(roman_values[char] for char in s)
    for i in range(len(s) - 1):
        if roman_values[s[i]] < roman_values[s[i + 1]]:
            total -= 2 * roman_values[s[i]]
    
    return total


def roman_to_int_state_machine(s: str) -> int:
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    subtraction_rules = {
        'I': {'V', 'X'},
        'X': {'L', 'C'},
        'C': {'D', 'M'}
    }
    
    result = 0
    prev_char = None
    
    for char in s:
        current_value = roman_values[char]
        if (prev_char and 
            prev_char in subtraction_rules and 
            char in subtraction_rules[prev_char]):
            result = result - roman_values[prev_char] + (current_value - roman_values[prev_char])
        else:
            result += current_value
        
        prev_char = char
    
    return result