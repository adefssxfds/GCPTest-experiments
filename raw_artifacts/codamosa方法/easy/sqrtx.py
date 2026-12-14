def my_sqrt(x: int) -> int:
    if x < 2:
        return x
    
    left, right = 1, x // 2
    
    while left <= right:
        mid = (left + right) // 2
        square = mid * mid
        
        if square == x:
            return mid
        elif square < x:
            left = mid + 1
            result = mid  # Keep track of valid result
        else:
            right = mid - 1
    
    return right  # or result


def my_sqrt_newton(x: int) -> int:
    if x < 2:
        return x
    guess = x
    
    while guess * guess > x:
        guess = (guess + x // guess) // 2
    
    return guess
