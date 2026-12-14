import unittest
from typing import List


def remove_duplicates(nums: List[int]) -> int:
    """双指针法（快慢指针）"""
    if not nums:
        return 0
    write_index = 1
    for read_index in range(1, len(nums)):
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_alternative(nums: List[int]) -> int:
    """记录最后一个唯一值法"""
    if not nums:
        return 0
    
    unique_count = 1
    last_unique = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] != last_unique:
            nums[unique_count] = nums[i]
            last_unique = nums[i]
            unique_count += 1
    
    return unique_count


def remove_duplicates_set_approach(nums: List[int]) -> int:
    """集合去重法"""
    if not nums:
        return 0
    
    seen = set()
    write_index = 0
    
    for read_index in range(len(nums)):
        if nums[read_index] not in seen:
            seen.add(nums[read_index])
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_optimized(nums: List[int]) -> int:
    """优化双指针法"""
    if len(nums) <= 1:
        return len(nums)
    
    j = 0  # Position for next unique element
    
    for i in range(1, len(nums)):
        if nums[i] != nums[j]:
            j += 1
            nums[j] = nums[i]
    
    return j + 1


class TestRemoveDuplicates(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入数组, 期望的k值, 期望的前k个元素)"""
        self.test_cases = [
            # (输入数组, 期望k, 期望前k个元素)
            ([1, 1, 2], 2, [1, 2]),
            ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], 5, [0, 1, 2, 3, 4]),
            ([1], 1, [1]),
            ([1, 1, 1, 1], 1, [1]),
            ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
            ([1, 1, 1, 2, 2, 3], 3, [1, 2, 3]),
            ([-1, -1, 0, 0, 1, 1], 3, [-1, 0, 1]),
            ([1, 2, 2, 2, 3, 3, 4], 4, [1, 2, 3, 4]),
            ([1, 1, 2, 2, 3, 3, 4, 4], 4, [1, 2, 3, 4]),
            ([1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4], 4, [1, 2, 3, 4]),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for nums_input, expected_k, expected_first_k in self.test_cases:
            # 创建副本，因为函数会原地修改
            nums_copy = nums_input.copy()
            with self.subTest(method=method.__name__, input=nums_input):
                k = method(nums_copy)
                # 检查返回的k值是否正确
                self.assertEqual(k, expected_k, f"输入 {nums_input}，期望 k={expected_k}，实际 k={k}")
                # 检查前k个元素是否正确
                self.assertEqual(
                    nums_copy[:k], expected_first_k,
                    f"输入 {nums_input}，前{k}个元素期望 {expected_first_k}，实际 {nums_copy[:k]}"
                )
    
    def test_remove_duplicates(self):
        """测试 remove_duplicates（双指针法）"""
        self._run_test_for_method(remove_duplicates)
    
    def test_remove_duplicates_alternative(self):
        """测试 remove_duplicates_alternative（记录最后一个唯一值法）"""
        self._run_test_for_method(remove_duplicates_alternative)
    
    def test_remove_duplicates_set_approach(self):
        """测试 remove_duplicates_set_approach（集合去重法）"""
        self._run_test_for_method(remove_duplicates_set_approach)
    
    def test_remove_duplicates_optimized(self):
        """测试 remove_duplicates_optimized（优化双指针法）"""
        self._run_test_for_method(remove_duplicates_optimized)
    
    def test_all_methods_consistency(self):
        """验证四种方法对所有用例的输出结果完全一致"""
        for nums_input, expected_k, expected_first_k in self.test_cases:
            with self.subTest(input=nums_input):
                nums1, nums2, nums3, nums4 = nums_input.copy(), nums_input.copy(), nums_input.copy(), nums_input.copy()
                k1 = remove_duplicates(nums1)
                k2 = remove_duplicates_alternative(nums2)
                k3 = remove_duplicates_set_approach(nums3)
                k4 = remove_duplicates_optimized(nums4)
                
                # 所有方法的k值应该一致
                self.assertEqual(k1, k2)
                self.assertEqual(k2, k3)
                self.assertEqual(k3, k4)
                self.assertEqual(k1, expected_k)
                
                # 所有方法的前k个元素应该一致
                self.assertEqual(nums1[:k1], nums2[:k2])
                self.assertEqual(nums2[:k2], nums3[:k3])
                self.assertEqual(nums3[:k3], nums4[:k4])
                self.assertEqual(nums1[:k1], expected_first_k)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 空数组（虽然题目约束长度>=1，但函数做了防御性处理）
        nums_empty = []
        self.assertEqual(remove_duplicates(nums_empty), 0)
        self.assertEqual(remove_duplicates_alternative(nums_empty), 0)
        self.assertEqual(remove_duplicates_set_approach(nums_empty), 0)
        self.assertEqual(remove_duplicates_optimized(nums_empty), 0)
        
        # 两个相同元素
        nums_two_same = [5, 5]
        self.assertEqual(remove_duplicates(nums_two_same), 1)
        self.assertEqual(nums_two_same[0], 5)
        
        # 两个不同元素
        nums_two_diff = [3, 7]
        self.assertEqual(remove_duplicates(nums_two_diff), 2)
        self.assertEqual(nums_two_diff[:2], [3, 7])
        
        # 最大长度，全部相同
        nums_max_same = [42] * 30000
        k = remove_duplicates_optimized(nums_max_same)
        self.assertEqual(k, 1)
        self.assertEqual(nums_max_same[0], 42)
        
        # 最大长度，无重复
        nums_max_unique = list(range(30000))
        k = remove_duplicates_optimized(nums_max_unique)
        self.assertEqual(k, 30000)
        self.assertEqual(nums_max_unique[:5], [0, 1, 2, 3, 4])
        
        # 包含最小值和最大值
        nums_min_max = [-100, -100, 0, 100, 100]
        k = remove_duplicates_optimized(nums_min_max)
        self.assertEqual(k, 3)
        self.assertEqual(nums_min_max[:3], [-100, 0, 100])


if __name__ == "__main__":
    unittest.main(verbosity=2)