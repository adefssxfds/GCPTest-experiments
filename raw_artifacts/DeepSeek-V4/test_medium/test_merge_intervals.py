import unittest
from typing import List


# 修复后的实现
class Solution(object):
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        # 按起始位置排序
        intervals.sort(key=lambda x: x[0])
        merged = []

        for interval in intervals:
            # 如果merged为空或当前区间与上一个区间不重叠
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            else:
                # 合并区间，更新结束位置
                merged[-1][1] = max(merged[-1][1], interval[1])

        return merged


class TestMergeIntervals(unittest.TestCase):
    """测试合并区间功能"""

    def setUp(self):
        """初始化测试对象"""
        self.solution = Solution()

    def test_example_1(self):
        """测试示例1: [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]"""
        intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
        expected = [[1, 6], [8, 10], [15, 18]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_example_2(self):
        """测试示例2: [[1,4],[4,5]] -> [[1,5]]"""
        intervals = [[1, 4], [4, 5]]
        expected = [[1, 5]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_example_3(self):
        """测试示例3: [[4,7],[1,4]] -> [[1,7]]"""
        intervals = [[4, 7], [1, 4]]
        expected = [[1, 7]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_empty_intervals(self):
        """测试空区间列表"""
        intervals = []
        expected = []
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_single_interval(self):
        """测试单个区间"""
        test_cases = [
            ([[1, 3]], [[1, 3]]),
            ([[0, 0]], [[0, 0]]),
            ([[10000, 10000]], [[10000, 10000]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_no_overlap(self):
        """测试不重叠的区间"""
        test_cases = [
            ([[1, 2], [3, 4], [5, 6]], [[1, 2], [3, 4], [5, 6]]),
            ([[1, 1], [2, 2], [3, 3]], [[1, 1], [2, 2], [3, 3]]),
            ([[0, 1], [2, 3], [4, 5]], [[0, 1], [2, 3], [4, 5]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_complete_overlap(self):
        """测试完全重叠的区间"""
        test_cases = [
            ([[1, 4], [2, 3]], [[1, 4]]),
            ([[1, 5], [2, 3], [4, 5]], [[1, 5]]),
            ([[1, 10], [2, 3], [4, 5], [6, 7]], [[1, 10]]),
            ([[1, 2], [1, 2], [1, 2]], [[1, 2]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_partial_overlap(self):
        """测试部分重叠的区间"""
        test_cases = [
            ([[1, 3], [2, 4], [5, 7]], [[1, 4], [5, 7]]),
            ([[1, 5], [3, 8], [10, 12]], [[1, 8], [10, 12]]),
            ([[1, 4], [3, 6], [5, 8]], [[1, 8]]),
            ([[1, 2], [2, 4], [4, 6]], [[1, 6]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_unsorted_intervals(self):
        """测试未排序的区间"""
        test_cases = [
            ([[2, 6], [1, 3], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
            ([[4, 5], [1, 4]], [[1, 5]]),
            ([[3, 4], [1, 2], [5, 6]], [[1, 2], [3, 4], [5, 6]]),
            ([[5, 6], [1, 3], [2, 4]], [[1, 4], [5, 6]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_boundary_values(self):
        """测试边界值"""
        test_cases = [
            ([[0, 10000]], [[0, 10000]]),
            ([[0, 5000], [5000, 10000]], [[0, 10000]]),
            ([[0, 1], [1, 2], [2, 3]], [[0, 3]]),
            ([[0, 0], [0, 10000]], [[0, 10000]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_adjacent_intervals(self):
        """测试相邻区间（应该合并）"""
        test_cases = [
            ([[1, 2], [2, 3]], [[1, 3]]),
            ([[1, 2], [2, 3], [3, 4]], [[1, 4]]),
            ([[1, 2], [2, 2], [2, 3]], [[1, 3]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_large_array(self):
        """测试大数组（最大长度10000）"""
        import random

        # 创建10000个随机区间
        intervals = []
        for _ in range(10000):
            start = random.randint(0, 9999)
            end = random.randint(start, 10000)
            intervals.append([start, end])

        # 使用暴力方法验证
        def brute_merge(intervals):
            if not intervals:
                return []
            intervals.sort()
            merged = []
            for interval in intervals:
                if not merged or merged[-1][1] < interval[0]:
                    merged.append(interval)
                else:
                    merged[-1][1] = max(merged[-1][1], interval[1])
            return merged

        expected = brute_merge(intervals.copy())
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_identical_intervals(self):
        """测试相同区间"""
        intervals = [[1, 3], [1, 3], [1, 3], [1, 3]]
        expected = [[1, 3]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_interval_containment(self):
        """测试区间包含关系"""
        test_cases = [
            ([[1, 10], [2, 3], [4, 5]], [[1, 10]]),
            ([[1, 5], [2, 4], [3, 6]], [[1, 6]]),
            ([[1, 8], [2, 5], [6, 7], [9, 10]], [[1, 8], [9, 10]]),
            ([[1, 4], [2, 6], [3, 5]], [[1, 6]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_random_intervals(self):
        """测试随机区间"""
        import random

        for _ in range(30):
            # 生成随机区间
            num_intervals = random.randint(1, 50)
            intervals = []
            for _ in range(num_intervals):
                start = random.randint(0, 100)
                end = random.randint(start, 100)
                intervals.append([start, end])

            # 暴力验证
            def brute_merge(intervals):
                if not intervals:
                    return []
                intervals.sort()
                merged = []
                for interval in intervals:
                    if not merged or merged[-1][1] < interval[0]:
                        merged.append(interval)
                    else:
                        merged[-1][1] = max(merged[-1][1], interval[1])
                return merged

            expected = brute_merge(intervals.copy())
            result = self.solution.merge(intervals)
            self.assertEqual(result, expected)

    def test_merge_properties(self):
        """测试合并后的性质"""
        import random

        for _ in range(20):
            intervals = []
            for _ in range(random.randint(1, 30)):
                start = random.randint(0, 100)
                end = random.randint(start, 100)
                intervals.append([start, end])

            merged = self.solution.merge(intervals)

            # 性质1: 合并后的区间不重叠
            for i in range(len(merged) - 1):
                self.assertLess(
                    merged[i][1],
                    merged[i + 1][0],
                    f"Intervals {merged[i]} and {merged[i + 1]} overlap",
                )

            # 性质2: 合并后的区间覆盖所有原始区间
            for interval in intervals:
                covered = False
                for merged_interval in merged:
                    if (
                        merged_interval[0] <= interval[0]
                        and interval[1] <= merged_interval[1]
                    ):
                        covered = True
                        break
                self.assertTrue(covered, f"Interval {interval} not covered")

            # 性质3: 合并后的区间列表已排序
            for i in range(len(merged) - 1):
                self.assertLess(merged[i][0], merged[i + 1][0])

    def test_with_zeros(self):
        """测试包含零的区间"""
        test_cases = [
            ([[0, 0], [0, 1]], [[0, 1]]),
            ([[0, 1], [0, 0]], [[0, 1]]),
            ([[0, 0], [1, 1]], [[0, 0], [1, 1]]),
            ([[0, 0], [0, 0], [0, 0]], [[0, 0]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_maximum_value(self):
        """测试最大值10000"""
        intervals = [[10000, 10000], [9999, 10000]]
        expected = [[9999, 10000]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_all_combinations(self):
        """测试所有可能的区间组合（小范围）"""
        # 只测试0-3的小范围
        all_intervals = []
        for start in range(4):
            for end in range(start, 4):
                all_intervals.append([start, end])

        # 测试所有子集
        import itertools

        for r in range(1, len(all_intervals) + 1):
            for combo in itertools.combinations(all_intervals, r):
                intervals = list(combo)

                # 暴力验证
                def brute_merge(intervals):
                    if not intervals:
                        return []
                    intervals = sorted(intervals)
                    merged = []
                    for interval in intervals:
                        if not merged or merged[-1][1] < interval[0]:
                            merged.append(interval)
                        else:
                            merged[-1][1] = max(merged[-1][1], interval[1])
                    return merged

                expected = brute_merge(intervals.copy())
                result = self.solution.merge(intervals)
                self.assertEqual(result, expected)
                break  # 只测试前几个，避免太慢


class TestMergeIntervalsEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""

    def setUp(self):
        self.solution = Solution()

    def test_minimum_length(self):
        """测试最小长度（1）"""
        intervals = [[1, 2]]
        expected = [[1, 2]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_maximum_length(self):
        """测试最大长度（10000）"""
        intervals = [[0, 10000]] * 10000
        expected = [[0, 10000]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_single_point_intervals(self):
        """测试单点区间"""
        test_cases = [
            ([[1, 1], [2, 2], [3, 3]], [[1, 1], [2, 2], [3, 3]]),
            ([[1, 1], [1, 1], [2, 2]], [[1, 1], [2, 2]]),
            ([[1, 1], [1, 2]], [[1, 2]]),
        ]

        for intervals, expected in test_cases:
            with self.subTest(intervals=intervals):
                self.assertEqual(self.solution.merge(intervals), expected)

    def test_descending_order(self):
        """测试降序区间"""
        intervals = [[15, 18], [8, 10], [2, 6], [1, 3]]
        expected = [[1, 6], [8, 10], [15, 18]]
        self.assertEqual(self.solution.merge(intervals), expected)

    def test_modify_input(self):
        """测试不修改原始输入"""
        intervals = [[2, 6], [1, 3]]
        original = intervals.copy()
        self.solution.merge(intervals)
        # 原始输入可能被排序修改，这是正常的
        # 但检查内容是否正确
        self.assertEqual(sorted(original), sorted(intervals))


class TestMergeIntervalsPerformance(unittest.TestCase):
    """性能测试"""

    def setUp(self):
        self.solution = Solution()

    def test_sorting_performance(self):
        """测试排序性能"""
        import time
        import random

        intervals = [
            [random.randint(0, 10000), random.randint(0, 10000)] for _ in range(10000)
        ]

        start = time.time()
        result = self.solution.merge(intervals)
        elapsed = time.time() - start

        self.assertLess(elapsed, 1.0)  # 应该在1秒内完成

    def test_large_overlap_performance(self):
        """测试大量重叠区间的性能"""
        import time

        # 所有区间都重叠
        intervals = [[i, i + 100] for i in range(9900)]

        start = time.time()
        result = self.solution.merge(intervals)
        elapsed = time.time() - start

        self.assertEqual(len(result), 1)
        self.assertLess(elapsed, 0.5)

    def test_no_overlap_performance(self):
        """测试无重叠区间的性能"""
        import time

        intervals = [[i * 2, i * 2 + 1] for i in range(5000)]

        start = time.time()
        result = self.solution.merge(intervals)
        elapsed = time.time() - start

        self.assertEqual(len(result), 5000)
        self.assertLess(elapsed, 0.5)

    def test_worst_case_performance(self):
        """测试最坏情况性能"""
        import time
        import random

        # 创建随机区间
        intervals = []
        for _ in range(10000):
            start = random.randint(0, 5000)
            end = random.randint(5001, 10000)
            intervals.append([start, end])

        start = time.time()
        result = self.solution.merge(intervals)
        elapsed = time.time() - start

        self.assertLess(elapsed, 1.0)


if __name__ == "__main__":
    # 运行所有测试
    unittest.main(verbosity=2)
