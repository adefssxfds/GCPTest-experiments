from typing import List
def remove_duplicates(nums: List[int]) -> int:
    if not nums:
        return 0
    write_index = 1
    for read_index in range(1, len(nums)):
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_alternative(nums: List[int]) -> int:
    if not nums:
        return 0
    
    unique_count = 1
    last_unique = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] != last_unique:
            nums[unique_count] = nums[i]
            last_unique = nums[i]
            unique_count += 1
    
    return unique_count


def remove_duplicates_set_approach(nums: List[int]) -> int:
    if not nums:
        return 0
    
    seen = set()
    write_index = 0
    
    for read_index in range(len(nums)):
        if nums[read_index] not in seen:
            seen.add(nums[read_index])
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_optimized(nums: List[int]) -> int:
    if len(nums) <= 1:
        return len(nums)
    
    j = 0  # Position for next unique element
    
    for i in range(1, len(nums)):
        if nums[i] != nums[j]:
            j += 1
            nums[j] = nums[i]
    
    return j + 1
