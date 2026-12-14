from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    seen_numbers = {}
    for current_index, current_number in enumerate(nums):
        complement = target - current_number
        if complement in seen_numbers:
            return [seen_numbers[complement], current_index]
        seen_numbers[current_number] = current_index
    raise ValueError("No valid solution found")


def two_sum_brute_force(nums: List[int], target: int) -> List[int]:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    raise ValueError("No valid solution found")