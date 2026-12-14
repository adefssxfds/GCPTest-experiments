from typing import List
def move_zeroes(nums: List[int]) -> None:

    if not nums:
        return
    write_index = 0
    for read_index in range(len(nums)):
        if nums[read_index] != 0:
            nums[write_index] = nums[read_index]
            write_index += 1
    for i in range(write_index, len(nums)):
        nums[i] = 0


def move_zeroes_optimal(nums: List[int]) -> None:
    if not nums:
        return
    for right in range(len(nums)):
        if nums[right] != 0:

            if left != right:
                nums[left], nums[right] = nums[right], nums[left]
            left += 1


def move_zeroes_stable(nums: List[int]) -> None:
    if not nums:
        return
    non_zero_count = 0
    
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[non_zero_count] = nums[i]
            non_zero_count += 1

    for i in range(non_zero_count, len(nums)):
        nums[i] = 0


def move_zeroes_two_pass(nums: List[int]) -> None:
    if not nums:
        return
    non_zeros = []
    zero_count = 0
    
    for num in nums:
        if num != 0:
            non_zeros.append(num)
        else:
            zero_count += 1
    for i in range(len(non_zeros)):
        nums[i] = non_zeros[i]
    
    for i in range(len(non_zeros), len(nums)):
        nums[i] = 0
