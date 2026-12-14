import unittest
from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """
    哈希表解法：一遍遍历，用字典记录已访问的数字及其索引
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    seen_numbers = {}
    for current_index, current_number in enumerate(nums):
        complement = target - current_number
        if complement in seen_numbers:
            return [seen_numbers[complement], current_index]
        seen_numbers[current_number] = current_index
    raise ValueError("No valid solution found")


def two_sum_brute_force(nums: List[int], target: int) -> List[int]:
    """
    暴力解法：双重循环枚举所有数对
    时间复杂度: O(n²)
    空间复杂度: O(1)
    """
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    raise ValueError("No valid solution found")


class TestTwoSum(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(nums, target, expected, description)"""
        self.test_cases = [
            # 基础用例
            ([2, 7, 11, 15], 9, [0, 1], "题目示例：2+7=9"),
            ([3, 2, 4], 6, [1, 2], "中间两个数相加"),
            ([3, 3], 6, [0, 1], "两个相同元素"),
            
            # 负数用例
            ([-1, -2, -3, -4, -5], -8, [2, 4], "全负数：-3+(-5)=-8"),
            ([-3, 4, 3, 90], 0, [0, 2], "一负一正相加为0"),
            ([-10, -1, 0, 1, 10], 0, [1, 3], "对称负正数：-1+1=0"),
            
            # 包含零的用例
            ([0, 0, 0, 0], 0, [0, 1], "全零数组"),
            ([0, 4, 3, 0], 0, [0, 3], "两个零相加"),
            ([0, 1, 2, 3], 3, [0, 3], "零与其他数相加"),
            
            # 大数用例
            ([1000000000, 1000000000], 2000000000, [0, 1], "大数相加：10^9+10^9"),
            ([-1000000000, 1000000000], 0, [0, 1], "大数正负抵消"),
            ([1, 1000000000, 999999999], 2000000000, [1, 2], "大数：10^9+999999999"),
            
            # 较大数组用例
            (list(range(1, 101)), 101, [0, 99], "1到100中1+100=101"),
            (list(range(1, 1001)), 1001, [0, 999], "1到1000中1+1000=1001"),
            
            # 目标值为负数
            ([1, 2, 3, 4, 5], -1, None, "无解情况（但题目保证有解，此用例用于异常测试）"),
        ]
    
    def _run_test_for_method(self, method, expect_exception=False):
        """辅助方法：对指定函数运行所有测试用例"""
        for nums, target, expected, description in self.test_cases:
            if expect_exception and expected is None:
                # 期望抛出异常的情况
                with self.subTest(method=method.__name__, nums=nums, target=target):
                    with self.assertRaises(ValueError):
                        method(nums, target)
            elif not expect_exception and expected is not None:
                # 正常情况
                with self.subTest(method=method.__name__, nums=nums, target=target, description=description):
                    result = method(nums, target)
                    # 验证结果长度和类型
                    self.assertIsInstance(result, list)
                    self.assertEqual(len(result), 2)
                    # 验证索引有效
                    self.assertTrue(0 <= result[0] < len(nums))
                    self.assertTrue(0 <= result[1] < len(nums))
                    self.assertNotEqual(result[0], result[1], "不能使用同一个元素两次")
                    # 验证和等于target
                    self.assertEqual(nums[result[0]] + nums[result[1]], target,
                                   f"nums[{result[0]}]+nums[{result[1]}]={nums[result[0]]}+{nums[result[1]]}≠{target}")
                    # 验证结果正确性（与期望一致，注意顺序可能不同）
                    self.assertEqual(sorted(result), sorted(expected),
                                   f"期望 {expected}，实际 {result}")
    
    def test_two_sum_hash_table(self):
        """测试哈希表解法"""
        self._run_test_for_method(two_sum, expect_exception=False)
    
    def test_two_sum_brute_force(self):
        """测试暴力解法"""
        self._run_test_for_method(two_sum_brute_force, expect_exception=False)
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有用例输出一致"""
        for nums, target, expected, description in self.test_cases:
            if expected is None:
                continue  # 跳过无解用例
            with self.subTest(nums=nums, target=target, description=description):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                self.assertEqual(sorted(result1), sorted(result2),
                               f"两种方法结果不一致: nums={nums}, target={target}")
    
    def test_example_from_description(self):
        """测试题目示例"""
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum(nums, target)
        self.assertEqual(result, [0, 1])
        self.assertEqual(nums[result[0]] + nums[result[1]], target)
        
        result2 = two_sum_brute_force(nums, target)
        self.assertEqual(result2, [0, 1])
    
    def test_minimum_array_size(self):
        """测试最小数组长度（2个元素）"""
        nums = [1, 2]
        target = 3
        result = two_sum(nums, target)
        self.assertEqual(sorted(result), [0, 1])
        
        result2 = two_sum_brute_force(nums, target)
        self.assertEqual(sorted(result2), [0, 1])
    
    def test_solution_at_beginning(self):
        """测试解在数组开头"""
        nums = [1, 2, 100, 200, 300]
        target = 3
        result = two_sum(nums, target)
        self.assertEqual(sorted(result), [0, 1])
    
    def test_solution_at_end(self):
        """测试解在数组末尾"""
        nums = [1, 2, 3, 4, 5, 6]
        target = 11
        result = two_sum(nums, target)
        self.assertEqual(sorted(result), [4, 5])
    
    def test_solution_in_middle(self):
        """测试解在数组中间"""
        nums = [1, 2, 3, 4, 5, 6, 7]
        target = 7
        result = two_sum(nums, target)
        # 可能的解：[0,5](1+6), [1,4](2+5), [2,3](3+4)
        self.assertIn(sorted(result), [[0, 5], [1, 4], [2, 3]])
    
    def test_duplicate_numbers(self):
        """测试数组中有重复数字"""
        nums = [1, 3, 3, 3, 5]
        target = 6
        result = two_sum(nums, target)
        # 3+3=6，需要两个不同的3
        self.assertEqual(nums[result[0]] + nums[result[1]], 6)
        self.assertNotEqual(result[0], result[1])
    
    def test_large_array_performance(self):
        """测试大数组性能"""
        import time
        
        # 构建一个大数组，解在最后
        nums = list(range(1, 10001))  # 1到10000
        target = 19999  # 9999 + 10000 = 19999
        
        # 测试哈希表解法
        start = time.time()
        result1 = two_sum(nums, target)
        time1 = time.time() - start
        self.assertEqual(sorted(result1), [9998, 9999])
        self.assertLess(time1, 0.1)  # 哈希表应该在0.1秒内完成
        
        # 测试暴力解法（可能较慢）
        start = time.time()
        result2 = two_sum_brute_force(nums, target)
        time2 = time.time() - start
        self.assertEqual(sorted(result2), [9998, 9999])
        # 暴力解法O(n²)，10000个元素可能需要较长时间，这里放宽限制
        self.assertLess(time2, 5.0)
    
    def test_no_solution_raises_exception(self):
        """测试无解情况抛出异常"""
        nums = [1, 2, 3, 4, 5]
        target = 100  # 不可能达到的目标值
        
        with self.assertRaises(ValueError):
            two_sum(nums, target)
        
        with self.assertRaises(ValueError):
            two_sum_brute_force(nums, target)
    
    def test_result_indices_are_valid(self):
        """验证返回的索引都在有效范围内且不相同"""
        nums = [5, 7, 3, 8, 1]
        target = 10
        
        result = two_sum(nums, target)
        self.assertTrue(0 <= result[0] < len(nums))
        self.assertTrue(0 <= result[1] < len(nums))
        self.assertNotEqual(result[0], result[1])
        self.assertEqual(nums[result[0]] + nums[result[1]], target)
    
    def test_hash_table_does_not_use_same_element_twice(self):
        """验证哈希表解法不会使用同一个元素两次"""
        nums = [3, 1, 5]
        target = 6  # 3+3=6，但只有一个3，应该用1+5=6
        
        result = two_sum(nums, target)
        self.assertNotEqual(result[0], result[1])
        self.assertEqual(nums[result[0]] + nums[result[1]], target)
        # 如果错误地用了同一个3，结果会是[0,0]，这里确保不是这种情况
    
    def test_order_of_indices(self):
        """验证返回的索引顺序：较小的索引在前"""
        nums = [7, 2, 11, 15]
        target = 9  # 7+2=9，索引为0和1
        
        result = two_sum(nums, target)
        self.assertEqual(result[0], 0)  # 先出现的索引应该在前
        self.assertEqual(result[1], 1)
        
        # 哈希表解法天然保证：先存入字典的索引一定更小
        result2 = two_sum_brute_force(nums, target)
        self.assertEqual(result2[0], 0)
        self.assertEqual(result2[1], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)