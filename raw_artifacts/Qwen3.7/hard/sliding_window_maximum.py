from typing import List
from collections import deque
import heapq


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    if not nums or k == 0:
        return []
    
    if k == 1:
        return nums
    
    dq = deque()  # Stores indices
    result = []
    
    for i in range(len(nums)):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
        
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result


def max_sliding_window_heap(nums: List[int], k: int) -> List[int]:
    if not nums or k == 0:
        return []
    heap = []
    result = []
    
    for i in range(len(nums)):
        heapq.heappush(heap, (-nums[i], i))
        
        while heap and heap[0][1] <= i - k:
            heapq.heappop(heap)
        
        if i >= k - 1:
            result.append(-heap[0][0])
    
    return result


def max_sliding_window_brute_force(nums: List[int], k: int) -> List[int]:
    if not nums or k == 0:
        return []
    
    result = []
    
    for i in range(len(nums) - k + 1):
        window_max = max(nums[i:i + k])
        result.append(window_max)
    
    return result
