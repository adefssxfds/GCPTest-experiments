import unittest
from typing import List


def remove_element(nums: List[int], val: int) -> int:
    """
    双指针法：快慢指针
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    write_index = 0
    for read_index in range(len(nums)):
        if nums[read_index] != val:
            nums[write_index] = nums[read_index]
            write_index += 1
    return write_index


def remove_element_two_pointers_swap(nums: List[int], val: int) -> int:
    """
    双指针交换法（适用于不要求保持顺序的场景）
    当遇到 val 时，用末尾元素覆盖它，减少写操作次数
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left <= right:
        if nums[left] == val:
            nums[left] = nums[right]
            right -= 1
        else:
            left += 1
    
    return left


def remove_element_list_comprehension(nums: List[int], val: int) -> int:
    """
    使用列表推导式（非原地，仅用于对比验证）
    注意：这种方法不符合题目"in-place"要求，仅用于测试对比
    """
    filtered = [x for x in nums if x != val]
    nums[:len(filtered)] = filtered
    return len(filtered)


class TestRemoveElement(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(输入数组, val, 期望的k值, 期望的前k个元素)"""
        self.test_cases = [
            # (输入数组, val, 期望k, 期望前k个元素)
            ([3, 2, 2, 3], 3, 2, [2, 2]),
            ([0, 1, 2, 2, 3, 0, 4, 2], 2, 5, [0, 1, 3, 0, 4]),
            ([1, 1, 1, 1], 1, 0, []),
            ([1, 2, 3, 4, 5], 6, 5, [1, 2, 3, 4, 5]),
            ([], 1, 0, []),
            ([5], 5, 0, []),
            ([5], 3, 1, [5]),
            ([2, 2, 2, 1, 2, 2], 2, 1, [1]),
            ([1, 2, 3, 4, 5], 1, 4, [2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 5, 4, [1, 2, 3, 4]),
            ([1, 2, 3, 2, 4, 2, 5], 2, 4, [1, 3, 4, 5]),
            ([0, 0, 0, 0, 0], 0, 0, []),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 9, [1, 2, 3, 4, 6, 7, 8, 9, 10]),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for nums_input, val, expected_k, expected_first_k in self.test_cases:
            # 创建副本，因为函数会原地修改
            nums_copy = nums_input.copy()
            with self.subTest(method=method.__name__, input=nums_input, val=val):
                k = method(nums_copy)
                # 检查返回的k值是否正确
                self.assertEqual(
                    k, expected_k,
                    f"输入 nums={nums_input}, val={val}，期望 k={expected_k}，实际 k={k}"
                )
                # 检查前k个元素是否正确（注意：swap方法不保证顺序，所以只检查元素集合）
                if method == remove_element_two_pointers_swap:
                    # 对于交换法，只检查前k个元素是否都 != val，且数量正确
                    for i in range(k):
                        self.assertNotEqual(
                            nums_copy[i], val,
                            f"输入 nums={nums_input}, val={val}，前k个元素中不应包含 val={val}"
                        )
                    # 检查非val元素的数量是否正确
                    non_val_count = sum(1 for x in nums_input if x != val)
                    self.assertEqual(k, non_val_count)
                else:
                    # 对于保持顺序的方法，检查前k个元素完全匹配
                    self.assertEqual(
                        nums_copy[:k], expected_first_k,
                        f"输入 nums={nums_input}, val={val}，前{k}个元素期望 {expected_first_k}，实际 {nums_copy[:k]}"
                    )
    
    def test_remove_element(self):
        """测试 remove_element（双指针法，保持顺序）"""
        self._run_test_for_method(remove_element)
    
    def test_remove_element_two_pointers_swap(self):
        """测试 remove_element_two_pointers_swap（双指针交换法，不保持顺序）"""
        self._run_test_for_method(remove_element_two_pointers_swap)
    
    def test_all_methods_consistency(self):
        """验证所有方法的k值一致，且前k个元素都不包含val"""
        for nums_input, val, expected_k, _ in self.test_cases:
            with self.subTest(input=nums_input, val=val):
                nums1, nums2, nums3 = nums_input.copy(), nums_input.copy(), nums_input.copy()
                k1 = remove_element(nums1)
                k2 = remove_element_two_pointers_swap(nums2)
                k3 = remove_element_list_comprehension(nums3)
                
                # 所有方法的k值应该一致
                self.assertEqual(k1, k2)
                self.assertEqual(k2, k3)
                self.assertEqual(k1, expected_k)
                
                # 所有方法的前k个元素都不应包含val
                self.assertNotIn(val, nums1[:k1])
                self.assertNotIn(val, nums2[:k2])
                self.assertNotIn(val, nums3[:k3])
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 空数组
        nums_empty = []
        self.assertEqual(remove_element(nums_empty, 5), 0)
        
        # 单元素数组 - 等于val
        nums_single_val = [5]
        self.assertEqual(remove_element(nums_single_val, 5), 0)
        
        # 单元素数组 - 不等于val
        nums_single_not_val = [3]
        self.assertEqual(remove_element(nums_single_not_val, 5), 1)
        self.assertEqual(nums_single_not_val[0], 3)
        
        # 所有元素都等于val
        nums_all_val = [2] * 100
        self.assertEqual(remove_element(nums_all_val, 2), 0)
        
        # 没有元素等于val
        nums_no_val = [1, 3, 5, 7, 9]
        self.assertEqual(remove_element(nums_no_val, 2), 5)
        self.assertEqual(nums_no_val[:5], [1, 3, 5, 7, 9])
        
        # 最大长度，交替出现
        nums_alternating = [0, 1] * 50  # 长度100
        self.assertEqual(remove_element(nums_alternating, 0), 50)
        self.assertEqual(remove_element(nums_alternating[:50], 1), 50)
        
        # val为边界值0
        nums_val_zero = [0, 1, 0, 2, 0, 3]
        self.assertEqual(remove_element(nums_val_zero, 0), 3)
        self.assertEqual(nums_val_zero[:3], [1, 2, 3])
        
        # val为边界值100
        nums_val_max = [50, 100, 50, 100, 25]
        self.assertEqual(remove_element(nums_val_max, 100), 3)
        self.assertEqual(nums_val_max[:3], [50, 50, 25])


if __name__ == "__main__":
    unittest.main(verbosity=2)