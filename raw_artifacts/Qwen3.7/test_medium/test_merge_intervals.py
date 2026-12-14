import unittest


# ==================== 题目解法 ====================
class Solution(object):
    def merge(self, intervals):
        """
        合并重叠区间
        思路：先按起始位置排序，然后依次合并
        时间复杂度: O(n log n) - 排序
        空间复杂度: O(1) - 不计结果数组
        """
        if not intervals:
            return []
        
        # 按起始位置排序（如果起始位置相同，按结束位置排序）
        intervals.sort(key=lambda x: (x[0], x[1]))
        
        merged = []
        for interval in intervals:
            # 如果merged为空，或者当前区间与上一个区间不重叠
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            else:
                # 重叠，合并：更新结束位置为两者较大值
                merged[-1][1] = max(merged[-1][1], interval[1])
        
        return merged


# ==================== 测试代码 ====================
class TestMergeIntervals(unittest.TestCase):
    """合并区间 - 单元测试"""

    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """示例1: [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]"""
        intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
        expected = [[1, 6], [8, 10], [15, 18]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_example_2(self):
        """示例2: [[1,4],[4,5]] -> [[1,5]]"""
        intervals = [[1, 4], [4, 5]]
        expected = [[1, 5]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_example_3(self):
        """示例3: [[4,7],[1,4]] -> [[1,7]]"""
        intervals = [[4, 7], [1, 4]]
        expected = [[1, 7]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_single_interval(self):
        """单个区间"""
        intervals = [[1, 4]]
        expected = [[1, 4]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_no_overlap(self):
        """无重叠区间"""
        intervals = [[1, 2], [3, 4], [5, 6]]
        expected = [[1, 2], [3, 4], [5, 6]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_all_overlap(self):
        """全部重叠"""
        intervals = [[1, 10], [2, 5], [3, 7]]
        expected = [[1, 10]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_nested_intervals(self):
        """嵌套区间"""
        intervals = [[1, 10], [2, 3], [4, 5]]
        expected = [[1, 10]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_contiguous_intervals(self):
        """首尾相连的区间"""
        intervals = [[1, 2], [2, 3], [3, 4]]
        expected = [[1, 4]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_unsorted_input(self):
        """未排序的输入"""
        intervals = [[5, 8], [1, 3], [2, 4], [7, 9]]
        expected = [[1, 4], [5, 9]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_same_start_different_end(self):
        """相同起点，不同终点"""
        intervals = [[1, 4], [1, 5], [1, 3]]
        expected = [[1, 5]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_same_end_different_start(self):
        """相同终点，不同起点"""
        intervals = [[1, 5], [2, 5], [3, 5]]
        expected = [[1, 5]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_multiple_merge_groups(self):
        """多组合并"""
        intervals = [[1, 3], [2, 6], [8, 10], [9, 12], [15, 18], [17, 20]]
        expected = [[1, 6], [8, 12], [15, 20]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_zero_length_intervals(self):
        """零长度区间（起点等于终点）"""
        intervals = [[1, 1], [2, 2], [1, 2]]
        expected = [[1, 2]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_large_intervals(self):
        """大数值区间"""
        intervals = [[0, 10000], [5000, 15000], [12000, 20000]]
        expected = [[0, 20000]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_two_intervals_overlap(self):
        """两个区间重叠的各种情况"""
        # 部分重叠
        self.assertEqual(self.solution.merge([[1, 5], [3, 7]]), [[1, 7]])
        # 完全包含
        self.assertEqual(self.solution.merge([[1, 10], [3, 5]]), [[1, 10]])
        # 首尾相接
        self.assertEqual(self.solution.merge([[1, 3], [3, 5]]), [[1, 5]])

    def test_empty_input(self):
        """空输入"""
        intervals = []
        expected = []
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_exact_duplicate_intervals(self):
        """完全重复的区间"""
        intervals = [[1, 3], [1, 3], [1, 3]]
        expected = [[1, 3]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)

    def test_complex_case(self):
        """复杂情况"""
        intervals = [[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]]
        expected = [[1, 10]]
        result = self.solution.merge(intervals)
        self.assertEqual(result, expected)


# ==================== 辅助函数：用于演示 ====================
def demo_merge_intervals(intervals):
    """演示合并区间"""
    solution = Solution()
    result = solution.merge([interval[:] for interval in intervals])  # 复制避免修改原数组
    print(f"输入: {intervals}")
    print(f"输出: {result}")
    print("-" * 40)


if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)

    # 可选：演示
    # demo_merge_intervals([[1,3],[2,6],[8,10],[15,18]])
    # demo_merge_intervals([[1,4],[4,5]])
    # demo_merge_intervals([[4,7],[1,4]])