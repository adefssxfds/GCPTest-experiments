def is_palindrome(x: int) -> bool:
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    
    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    return x == reversed_half or x == reversed_half // 10


def is_palindrome_string_conversion(x: int) -> bool:
    s = str(x)
    return s == s[::-1]


def is_palindrome_full_reversal(x: int) -> bool:
    if x < 0:
        return False
    
    original = x
    reversed_num = 0
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    
    return original == reversed_num


def is_palindrome_recursive(x: int) -> bool:
    if x < 0:
        return False
    
    def get_digit_count(num: int) -> int:
        if num == 0:
            return 1
        count = 0
        while num > 0:
            count += 1
            num //= 10
        return count
    
    def helper(num: int, digits: int) -> bool:
        if digits <= 1:
            return True
        first_digit = num // (10 ** (digits - 1))
        last_digit = num % 10
        if first_digit != last_digit:
            return False
        middle = (num % (10 ** (digits - 1))) // 10
        return helper(middle, digits - 2)
    
    return helper(x, get_digit_count(x))


def is_palindrome_list_approach(x: int) -> bool:
    if x < 0:
        return False
    digits = []
    temp = x

    if temp == 0:
        return True
    
    while temp > 0:
        digits.append(temp % 10)
        temp //= 10
    left, right = 0, len(digits) - 1
    
    while left < right:
        if digits[left] != digits[right]:
            return False
        left += 1
        right -= 1
    
    return True