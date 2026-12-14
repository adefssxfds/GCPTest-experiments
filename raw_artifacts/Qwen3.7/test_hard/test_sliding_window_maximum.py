import unittest
from typing import List
from collections import deque
import heapq


# ================= 你的原始代码部分 =================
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
        window_max = max(nums[i : i + k])
        result.append(window_max)

    return result


# ================================================


# ================= 测试代码部分 =================
class TestSlidingWindowMax(unittest.TestCase):
    """
    为了测试的完整性，我们将三种算法放在一个列表中，
    对每组测试用例，验证三种算法的输出是否都符合预期。
    """

    def setUp(self):
        self.algorithms = [
            ("Monotonic Queue", max_sliding_window),
            ("Max Heap", max_sliding_window_heap),
            ("Brute Force", max_sliding_window_brute_force),
        ]

    def run_test_cases(self, test_cases):
        """
        辅助方法：遍历所有算法和测试用例
        test_cases: list of tuple (nums, k, expected)
        """
        for algo_name, algo_func in self.algorithms:
            for nums, k, expected in test_cases:
                with self.subTest(algo=algo_name, nums=nums, k=k):
                    result = algo_func(nums, k)
                    self.assertEqual(
                        result,
                        expected,
                        msg=f"Failed in [{algo_name}] with nums={nums}, k={k}. "
                        f"Expected {expected}, but got {result}",
                    )

    def test_examples(self):
        """测试题目提供的示例"""
        test_cases = [
            ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]),
            ([1], 1, [1]),
        ]
        self.run_test_cases(test_cases)

    def test_k_equals_1(self):
        """测试 k=1 的情况，最大值就是数组本身"""
        test_cases = [
            ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4, 5]),
            ([-5, -4, -3], 1, [-5, -4, -3]),
        ]
        self.run_test_cases(test_cases)

    def test_k_equals_length(self):
        """测试 k 等于数组长度的情况，结果应该只有一个元素"""
        test_cases = [
            ([1, 3, -1, -3], 4, [3]),
            ([5, 5, 5, 5], 4, [5]),
        ]
        self.run_test_cases(test_cases)

    def test_negative_numbers(self):
        """测试包含负数的数组"""
        test_cases = [
            ([-1, -2, -3, -4], 2, [-1, -2, -3]),
            ([-5, -1, -3, -2], 3, [-1, -1]),
        ]
        self.run_test_cases(test_cases)

    def test_duplicate_elements(self):
        """测试包含大量重复元素的数组"""
        test_cases = [
            ([7, 7, 7, 7], 2, [7, 7, 7]),
            ([1, 2, 2, 1], 2, [2, 2, 2]),
        ]
        self.run_test_cases(test_cases)

    def test_descending_and_ascending(self):
        """测试严格递减和严格递增的数组"""
        test_cases = [
            ([5, 4, 3, 2, 1], 3, [5, 4, 3]),  # 严格递减
            ([1, 2, 3, 4, 5], 3, [3, 4, 5]),  # 严格递增
        ]
        self.run_test_cases(test_cases)

    def test_edge_cases(self):
        """测试边界条件"""
        # 空数组
        self.assertEqual(max_sliding_window([], 3), [])
        self.assertEqual(max_sliding_window_heap([], 3), [])
        self.assertEqual(max_sliding_window_brute_force([], 3), [])

        # k=0 的情况
        self.assertEqual(max_sliding_window([1, 2, 3], 0), [])
        self.assertEqual(max_sliding_window_heap([1, 2, 3], 0), [])
        self.assertEqual(max_sliding_window_brute_force([1, 2, 3], 0), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
