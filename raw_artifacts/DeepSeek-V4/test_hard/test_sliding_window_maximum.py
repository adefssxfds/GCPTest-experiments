import unittest
from typing import List
from collections import deque
import heapq


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    if not nums or k == 0:
        return []

    if k == 1:
        return nums

    dq = deque()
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
        window_max = max(nums[i : i + k])
        result.append(window_max)

    return result


class TestSlidingWindowMaximum(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        expected = [3, 3, 5, 5, 6, 7]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_example2(self):
        """测试示例2: 单元素数组"""
        nums = [1]
        k = 1
        expected = [1]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_k_equals_1(self):
        """测试k=1的情况"""
        nums = [1, 2, 3, 4, 5]
        k = 1
        expected = [1, 2, 3, 4, 5]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_k_equals_length(self):
        """测试k等于数组长度"""
        nums = [1, 5, 3, 9, 2]
        k = 5
        expected = [9]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_decreasing_array(self):
        """测试递减数组"""
        nums = [9, 8, 7, 6, 5, 4]
        k = 3
        expected = [9, 8, 7, 6]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_increasing_array(self):
        """测试递增数组"""
        nums = [1, 2, 3, 4, 5, 6]
        k = 3
        expected = [3, 4, 5, 6]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_all_equal(self):
        """测试所有元素相等"""
        nums = [5, 5, 5, 5, 5]
        k = 3
        expected = [5, 5, 5]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_negative_numbers(self):
        """测试负数"""
        nums = [-1, -3, -5, -2, -4, -6]
        k = 3
        expected = [-1, -2, -2, -2]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_mixed_positive_negative(self):
        """测试正负数混合"""
        nums = [2, -5, 3, -1, 8, -6, 4]
        k = 3
        expected = [3, 3, 8, 8, 8]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_large_values(self):
        """测试大值"""
        nums = [10000, 9999, 10000, 9998]
        k = 2
        expected = [10000, 10000, 10000]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_zigzag_pattern(self):
        """测试锯齿模式"""
        nums = [1, 5, 2, 6, 3, 7, 4, 8]
        k = 3
        expected = [5, 6, 6, 7, 7, 8]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_empty_array(self):
        """测试空数组"""
        nums = []
        k = 3
        expected = []

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_large_k(self):
        """测试较大的k值"""
        nums = [1, 3, 5, 7, 9, 11, 13]
        k = 4
        expected = [7, 9, 11, 13]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_duplicates_in_window(self):
        """测试窗口内有重复值"""
        nums = [1, 3, 3, 3, 1, 2]
        k = 3
        expected = [3, 3, 3, 3]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_performance_large_array(self):
        """测试大数组性能"""
        nums = list(range(100000))
        k = 5000
        expected = [i + k - 1 for i in range(100000 - k + 1)]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)

    def test_all_implementations_consistency(self):
        """测试所有实现的一致性"""
        test_cases = [
            ([1, 3, -1, -3, 5, 3, 6, 7], 3),
            ([1, 2, 3, 4, 5, 6], 2),
            ([6, 5, 4, 3, 2, 1], 3),
            ([2, 4, 6, 8, 10], 1),
            ([1, 1, 1, 1, 1], 4),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),
        ]

        for nums, k in test_cases:
            with self.subTest(nums=nums, k=k):
                result1 = max_sliding_window(nums, k)
                result2 = max_sliding_window_heap(nums, k)
                result3 = max_sliding_window_brute_force(nums, k)
                self.assertEqual(result1, result2)
                self.assertEqual(result1, result3)

    def test_edge_case_k_0(self):
        """测试k=0的边缘情况"""
        nums = [1, 2, 3]
        k = 0
        expected = []

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_single_element_array_k_1(self):
        """测试单元素数组且k=1"""
        nums = [42]
        k = 1
        expected = [42]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_maximum_at_beginning(self):
        """测试最大值在开头"""
        nums = [10, 1, 2, 3, 4, 5]
        k = 3
        expected = [10, 3, 4, 5]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)

    def test_maximum_at_end(self):
        """测试最大值在结尾"""
        nums = [1, 2, 3, 4, 5, 10]
        k = 3
        expected = [3, 4, 5, 10]

        result1 = max_sliding_window(nums, k)
        result2 = max_sliding_window_heap(nums, k)
        result3 = max_sliding_window_brute_force(nums, k)

        self.assertEqual(result1, expected)
        self.assertEqual(result2, expected)
        self.assertEqual(result3, expected)


if __name__ == "__main__":
    unittest.main()
