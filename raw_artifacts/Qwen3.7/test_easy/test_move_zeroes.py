import unittest
from typing import List


def move_zeroes(nums: List[int]) -> None:
    """两遍扫描法：先覆盖非零元素，再补零"""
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
    """双指针交换法（最优解）：一遍扫描，遇到非零就交换"""
    if not nums:
        return
    left = 0  # 【修复】原代码缺少 left 的初始化
    for right in range(len(nums)):
        if nums[right] != 0:
            if left != right:
                nums[left], nums[right] = nums[right], nums[left]
            left += 1


def move_zeroes_stable(nums: List[int]) -> None:
    """覆盖+补零法：与第一个方法逻辑相同，变量名不同"""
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
    """两遍法（使用额外列表）：先收集非零，再写回原数组"""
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


class TestMoveZeroes(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入, 期望输出)"""
        self.test_cases = [
            ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
            ([0], [0]),
            ([1, 2, 3], [1, 2, 3]),          # 无零的情况
            ([0, 0, 0], [0, 0, 0]),          # 全是零
            ([1, 0, 0, 0], [1, 0, 0, 0]),    # 零在末尾
            ([0, 0, 0, 1], [1, 0, 0, 0]),    # 零在前端
            ([0, 1, 0, 0, 2, 0, 3], [1, 2, 3, 0, 0, 0, 0]),  # 多个零穿插
            ([-1, 0, 5, 0, -3], [-1, 5, -3, 0, 0]),  # 包含负数
            ([0, 0, 1], [1, 0, 0]),          # 两个零一个非零
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for nums, expected in self.test_cases:
            # 创建副本，因为函数会原地修改数组
            nums_copy = nums.copy()
            method(nums_copy)
            with self.subTest(method=method.__name__, nums=nums):
                self.assertEqual(
                    nums_copy, expected,
                    f"输入 {nums}，期望 {expected}，实际得到 {nums_copy}"
                )
    
    def test_move_zeroes(self):
        """测试 move_zeroes（两遍扫描法）"""
        self._run_test_for_method(move_zeroes)
    
    def test_move_zeroes_optimal(self):
        """测试 move_zeroes_optimal（双指针交换法）"""
        self._run_test_for_method(move_zeroes_optimal)
    
    def test_move_zeroes_stable(self):
        """测试 move_zeroes_stable（覆盖+补零法）"""
        self._run_test_for_method(move_zeroes_stable)
    
    def test_move_zeroes_two_pass(self):
        """测试 move_zeroes_two_pass（两遍法+额外列表）"""
        self._run_test_for_method(move_zeroes_two_pass)
    
    def test_all_methods_consistency(self):
        """验证四种方法对所有用例的输出结果完全一致"""
        for nums, expected in self.test_cases:
            with self.subTest(nums=nums):
                nums1, nums2, nums3, nums4 = nums.copy(), nums.copy(), nums.copy(), nums.copy()
                move_zeroes(nums1)
                move_zeroes_optimal(nums2)
                move_zeroes_stable(nums3)
                move_zeroes_two_pass(nums4)
                self.assertEqual(nums1, nums2)
                self.assertEqual(nums2, nums3)
                self.assertEqual(nums3, nums4)
                self.assertEqual(nums1, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)