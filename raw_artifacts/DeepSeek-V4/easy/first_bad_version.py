def is_bad_version(version: int) -> bool:
    pass

def first_bad_version(n: int) -> int:
    left, right = 1, n
    
    while left < right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if is_bad_version(mid):
            right = mid  # mid could be the first bad version
        else:
            left = mid + 1  # mid is good, so first bad is after mid
    
    return left


def first_bad_version_alternative(n: int) -> int:
    left, right = 1, n
    first_bad = n
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if is_bad_version(mid):
            first_bad = mid
            right = mid - 1
        else:
            left = mid + 1
    
    return first_bad
