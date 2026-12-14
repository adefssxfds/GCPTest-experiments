from typing import List, Set
from collections import Counter


def single_number(nums: List[int]) -> int:
    result = 0
    for num in nums:
        result ^= num
    
    return result


def single_number_hash_set(nums: List[int]) -> int:
    seen: Set[int] = set()
    
    for num in nums:
        if num in seen:
            seen.remove(num)
        else:
            seen.add(num)
    return seen.pop()


def single_number_counter(nums: List[int]) -> int:
    count = Counter(nums)
    for num, freq in count.items():
        if freq == 1:
            return num
    raise ValueError("No single number found")


def single_number_sum_trick(nums: List[int]) -> int:
    unique_nums = set(nums)
    
    # 2 * sum of unique numbers - sum of all numbers = single number
    return 2 * sum(unique_nums) - sum(nums)


def single_number_sorting(nums: List[int]) -> int:
    nums.sort()
    for i in range(0, len(nums) - 1, 2):
        if nums[i] != nums[i + 1]:
            return nums[i]
    return nums[-1]