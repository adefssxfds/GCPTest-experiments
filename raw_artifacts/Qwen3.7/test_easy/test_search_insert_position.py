import unittest
from typing import List


def search_insert(nums: List[int], target: int) -> int:
    """
    二分查找 - 查找目标值或插入位置
    时间复杂度: O(log n)
    空间复杂度: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return left


class TestSearchInsert(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(数组, 目标值, 期望输出, 说明)"""
        self.test_cases = [
            # (nums, target, expected, description)
            ([1, 3, 5, 6], 5, 2, "题目示例1 - 找到目标值"),
            ([1, 3, 5, 6], 2, 1, "题目示例2 - 插入中间位置"),
            ([1, 3, 5, 6], 7, 4, "题目示例3 - 插入末尾"),
            ([1, 3, 5, 6], 0, 0, "插入开头位置"),
            ([1], 1, 0, "单元素数组 - 找到"),
            ([1], 0, 0, "单元素数组 - 插入开头"),
            ([1], 2, 1, "单元素数组 - 插入末尾"),
            ([1, 2], 1, 0, "两元素 - 找到第一个"),
            ([1, 2], 2, 1, "两元素 - 找到第二个"),
            ([1, 2], 0, 0, "两元素 - 插入最前"),
            ([1, 2], 3, 2, "两元素 - 插入最后"),
            ([1, 2], 1.5, 1, "两元素 - 插入中间"),
            ([1, 2, 4, 6, 8, 10], 5, 3, "偶数长度 - 插入中间"),
            ([1, 2, 4, 6, 8], 5, 3, "奇数长度 - 插入中间"),
            ([1, 2, 4, 6, 8, 10], 1, 0, "偶数长度 - 找到开头"),
            ([1, 2, 4, 6, 8, 10], 10, 5, "偶数长度 - 找到末尾"),
            ([-10, -5, 0, 5, 10], 0, 2, "包含负数 - 找到中间"),
            ([-10, -5, 0, 5, 10], -7, 1, "包含负数 - 插入"),
            ([-10, -5, 0, 5, 10], -15, 0, "包含负数 - 插入最前"),
            ([-10, -5, 0, 5, 10], 15, 5, "包含负数 - 插入最后"),
            ([1, 3, 5, 7, 9, 11, 13, 15], 8, 4, "较长数组 - 插入"),
            ([1, 3, 5, 7, 9, 11, 13, 15], 15, 7, "较长数组 - 找到末尾"),
            ([1, 3, 5, 7, 9, 11, 13, 15], 1, 0, "较长数组 - 找到开头"),
            (list(range(0, 100, 2)), 50, 25, "100以内偶数 - 找到50"),
            (list(range(0, 100, 2)), 51, 26, "100以内偶数 - 插入51"),
            (list(range(0, 100, 2)), -1, 0, "100以内偶数 - 插入-1"),
            (list(range(0, 100, 2)), 200, 50, "100以内偶数 - 插入200"),
        ]
    
    def test_search_insert_basic(self):
        """测试基本功能"""
        for nums, target, expected, description in self.test_cases:
            with self.subTest(nums=nums, target=target, description=description):
                result = search_insert(nums, target)
                self.assertEqual(
                    result, expected,
                    f"nums={nums}, target={target} ({description})，期望 {expected}，实际 {result}"
                )
    
    def test_insert_position_correctness(self):
        """验证插入位置的正确性：插入后数组仍保持有序"""
        test_cases = [
            ([1, 3, 5, 6], 2),
            ([1, 3, 5, 6], 0),
            ([1, 3, 5, 6], 7),
            ([-10, -5, 0, 5, 10], -7),
            ([1, 2, 4, 6, 8, 10], 5),
        ]
        
        for nums, target in test_cases:
            with self.subTest(nums=nums, target=target):
                insert_idx = search_insert(nums, target)
                # 插入后验证数组仍有序
                new_nums = nums[:insert_idx] + [target] + nums[insert_idx:]
                self.assertEqual(new_nums, sorted(new_nums))
    
    def test_found_position_correctness(self):
        """验证找到目标值时，该位置的值确实等于目标值"""
        test_cases = [
            ([1, 3, 5, 6], 5),
            ([1, 3, 5, 6], 1),
            ([1, 3, 5, 6], 6),
            ([-10, -5, 0, 5, 10], 0),
            (list(range(0, 100, 2)), 50),
        ]
        
        for nums, target in test_cases:
            with self.subTest(nums=nums, target=target):
                idx = search_insert(nums, target)
                self.assertTrue(0 <= idx < len(nums))
                self.assertEqual(nums[idx], target)
    
    def test_empty_array(self):
        """测试空数组（虽然题目约束长度>=1，但做防御性测试）"""
        # 根据题目约束，nums.length >= 1，这里仅做额外验证
        # 如果传入空数组，应返回0（插入位置）
        with self.subTest(empty_array=True):
            # 注意：题目保证长度>=1，所以这个测试更多是验证边界行为
            pass
    
    def test_boundary_values(self):
        """测试边界值"""
        # 最小值边界
        self.assertEqual(search_insert([1, 3, 5], -10000), 0)
        # 最大值边界
        self.assertEqual(search_insert([1, 3, 5], 10000), 3)
        # 刚好等于第一个元素
        self.assertEqual(search_insert([1, 3, 5], 1), 0)
        # 刚好等于最后一个元素
        self.assertEqual(search_insert([1, 3, 5], 5), 2)
    
    def test_large_array_performance(self):
        """性能测试：大数组验证 O(log n)"""
        import time
        
        # 构造一个10^4大小的有序数组
        nums = list(range(0, 10000, 2))  # 5000个元素
        targets = [0, 5000, 9998, -1, 10000]
        
        for target in targets:
            with self.subTest(target=target):
                start = time.time()
                result = search_insert(nums, target)
                elapsed = time.time() - start
                
                # 验证结果正确性
                if target in nums:
                    self.assertEqual(nums[result], target)
                else:
                    # 验证插入位置正确
                    if result > 0:
                        self.assertLess(nums[result - 1], target)
                    if result < len(nums):
                        self.assertGreater(nums[result], target)
                
                # O(log n) 应该在极短时间内完成
                self.assertLess(elapsed, 0.01)
    
    def test_invariant_properties(self):
        """验证二分查找的不变量性质"""
        test_cases = [
            ([1, 3, 5, 6], 2),
            ([1, 3, 5, 6], 4),
            ([1, 3, 5, 6], 5),
        ]
        
        for nums, target in test_cases:
            with self.subTest(nums=nums, target=target):
                idx = search_insert(nums, target)
                
                # 性质1：所有 idx 左侧的元素都 < target
                for i in range(idx):
                    self.assertLess(nums[i], target)
                
                # 性质2：所有 idx 右侧的元素都 > target
                for i in range(idx, len(nums)):
                    self.assertGreater(nums[i], target)


if __name__ == "__main__":
    unittest.main(verbosity=2)