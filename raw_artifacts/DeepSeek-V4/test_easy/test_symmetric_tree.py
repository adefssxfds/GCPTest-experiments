import unittest
from typing import List
import random

# 这里复制您提供的两种实现
def two_sum(nums: List[int], target: int) -> List[int]:
    seen_numbers = {}
    for current_index, current_number in enumerate(nums):
        complement = target - current_number
        if complement in seen_numbers:
            return [seen_numbers[complement], current_index]
        seen_numbers[current_number] = current_index
    raise ValueError("No valid solution found")


def two_sum_brute_force(nums: List[int], target: int) -> List[int]:
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    raise ValueError("No valid solution found")


class TestTwoSum(unittest.TestCase):
    """测试两数之和功能"""
    
    def test_example(self):
        """测试示例: nums=[2,7,11,15], target=9 -> [0,1]"""
        nums = [2, 7, 11, 15]
        target = 9
        
        result1 = two_sum(nums, target)
        result2 = two_sum_brute_force(nums, target)
        
        # 验证结果正确性
        self.assertEqual(sorted(result1), [0, 1])
        self.assertEqual(sorted(result2), [0, 1])
        self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
        self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_basic_cases(self):
        """测试基本用例"""
        test_cases = [
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 2, 4], 6, [1, 2]),
            ([3, 3], 6, [0, 1]),
            ([1, 2, 3, 4, 5], 9, [3, 4]),
            ([1, 2, 3, 4, 5], 7, [2, 4]),
            ([1, 2, 3, 4, 5], 3, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                # 结果可能是顺序不同的索引，所以使用排序后比较
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                
                # 验证和等于目标
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_negative_numbers(self):
        """测试包含负数的数组"""
        test_cases = [
            ([-1, -2, -3, -4, -5], -8, [2, 4]),
            ([1, -2, 3, -4, 5], 1, [1, 2]),
            ([-1, 0, 1, 2, 3], 2, [0, 3]),
            ([-5, -3, -1, 1, 3, 5], 0, [1, 4]),
            ([-10, -5, 0, 5, 10], -15, [0, 1]),
            ([-3, 4, 3, 90], 0, [0, 2]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_large_numbers(self):
        """测试大数值"""
        test_cases = [
            ([10**9, 10**9], 2*10**9, [0, 1]),
            ([10**9, -10**9, 0], 0, [0, 1]),
            ([10**8, 10**9, 10**9], 2*10**9, [1, 2]),
            ([10**9, 10**9, 10**9], 2*10**9, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_duplicate_values(self):
        """测试包含重复值的数组"""
        test_cases = [
            ([3, 3], 6, [0, 1]),
            ([2, 2, 3, 3], 4, [0, 1]),
            ([2, 2, 3, 3], 5, [2, 3]),
            ([1, 1, 1, 2, 2], 3, [0, 3]),
            ([1, 1, 1, 1, 1], 2, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_minimum_length(self):
        """测试最小长度（2个元素）"""
        test_cases = [
            ([1, 2], 3, [0, 1]),
            ([1, 2], 4, None),  # 无解，应抛出异常
            ([-5, 5], 0, [0, 1]),
            ([10, 20], 30, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                if expected is None:
                    # 期望抛出异常
                    with self.assertRaises(ValueError):
                        two_sum(nums, target)
                    with self.assertRaises(ValueError):
                        two_sum_brute_force(nums, target)
                else:
                    result1 = two_sum(nums, target)
                    result2 = two_sum_brute_force(nums, target)
                    
                    self.assertEqual(sorted(result1), sorted(expected))
                    self.assertEqual(sorted(result2), sorted(expected))
                    self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                    self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_large_array(self):
        """测试大数组（最大长度 10^4）"""
        import random
        
        # 创建一个包含 10000 个元素的数组
        nums = list(range(-5000, 5000))
        random.shuffle(nums)
        
        # 选择两个不同的索引
        idx1, idx2 = random.sample(range(len(nums)), 2)
        target = nums[idx1] + nums[idx2]
        
        result1 = two_sum(nums, target)
        result2 = two_sum_brute_force(nums, target)
        
        # 验证结果
        self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
        self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
        self.assertNotEqual(result1[0], result1[1])
        self.assertNotEqual(result2[0], result2[1])
    
    def test_random_cases(self):
        """测试随机生成的用例"""
        for _ in range(20):
            # 生成随机数组
            length = random.randint(2, 100)
            nums = [random.randint(-10**6, 10**6) for _ in range(length)]
            
            # 选择两个不同索引作为答案
            idx1, idx2 = random.sample(range(length), 2)
            target = nums[idx1] + nums[idx2]
            
            # 测试两种实现
            result1 = two_sum(nums, target)
            result2 = two_sum_brute_force(nums, target)
            
            # 验证结果
            self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
            self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
            self.assertNotEqual(result1[0], result1[1])
            self.assertNotEqual(result2[0], result2[1])
    
    def test_result_order(self):
        """测试返回结果可以按任意顺序"""
        test_cases = [
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 2, 4], 6, [1, 2]),
            ([1, 2, 3, 4], 5, [0, 3]),
        ]
        
        for nums, target, possible_results in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                # 验证结果是一个包含两个索引的列表
                self.assertEqual(len(result1), 2)
                self.assertEqual(len(result2), 2)
                
                # 验证索引在范围内
                self.assertTrue(0 <= result1[0] < len(nums))
                self.assertTrue(0 <= result1[1] < len(nums))
                self.assertTrue(0 <= result2[0] < len(nums))
                self.assertTrue(0 <= result2[1] < len(nums))
                
                # 验证索引不同
                self.assertNotEqual(result1[0], result1[1])
                self.assertNotEqual(result2[0], result2[1])
                
                # 验证和等于目标
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
                
                # 验证索引是期望的（可能顺序不同）
                self.assertIn(sorted(result1), [sorted(possible_results)])
                self.assertIn(sorted(result2), [sorted(possible_results)])
    
    def test_all_implementations_consistent(self):
        """测试两种实现的一致性"""
        import random
        
        for _ in range(30):
            length = random.randint(2, 50)
            nums = [random.randint(-100, 100) for _ in range(length)]
            
            # 选择两个不同索引
            idx1, idx2 = random.sample(range(length), 2)
            target = nums[idx1] + nums[idx2]
            
            result1 = two_sum(nums, target)
            result2 = two_sum_brute_force(nums, target)
            
            # 两种实现应该返回有效的索引
            self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
            self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
            
            # 两种实现的结果可能顺序不同，但都有效
            self.assertNotEqual(result1[0], result1[1])
            self.assertNotEqual(result2[0], result2[1])


class TestTwoSumEdgeCases(unittest.TestCase):
    """测试边界情况和异常处理"""
    
    def test_no_solution(self):
        """测试无解的情况（应该抛出异常）"""
        test_cases = [
            ([1, 2, 3], 10),
            ([1, 1, 1], 3),
            ([1, 2, 3, 4], 10),
            ([-1, -2, -3], -10),
            ([0, 0, 0], 1),
        ]
        
        for nums, target in test_cases:
            with self.subTest(nums=nums, target=target):
                with self.assertRaises(ValueError):
                    two_sum(nums, target)
                with self.assertRaises(ValueError):
                    two_sum_brute_force(nums, target)
    
    def test_zero_target(self):
        """测试目标为0的情况"""
        test_cases = [
            ([1, -1, 2, -2], 0, [0, 1]),
            ([-3, 1, 2, -1], 0, [1, 3]),
            ([0, 1, 2, 3], 0, [0, 3]),
            ([-5, -4, 4, 5], 0, [0, 3]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_same_value_different_indices(self):
        """测试相同值但不同索引的情况"""
        test_cases = [
            ([1, 1], 2, [0, 1]),
            ([1, 1, 1], 2, [0, 1]),
            ([2, 2, 2, 2], 4, [0, 1]),
            ([5, 5, 5, 5, 5], 10, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_boundary_values(self):
        """测试边界值（-10^9 和 10^9）"""
        test_cases = [
            ([10**9, 10**9, -10**9], 2*10**9, [0, 1]),
            ([10**9, -10**9, 10**9], 0, [0, 1]),
            ([-10**9, 10**9, 0], 0, [0, 1]),
            ([10**9, 10**9, 10**9], 2*10**9, [0, 1]),
            ([-10**9, -10**9, 10**9], -2*10**9, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_input_type(self):
        """测试输入类型"""
        nums = [1, 2, 3]
        target = 3
        
        result1 = two_sum(nums, target)
        result2 = two_sum_brute_force(nums, target)
        
        # 验证返回类型
        self.assertIsInstance(result1, list)
        self.assertIsInstance(result2, list)
        self.assertEqual(len(result1), 2)
        self.assertEqual(len(result2), 2)
        
        # 验证元素类型
        self.assertIsInstance(result1[0], int)
        self.assertIsInstance(result1[1], int)
        self.assertIsInstance(result2[0], int)
        self.assertIsInstance(result2[1], int)
    
    def test_modify_input(self):
        """测试函数不修改输入数组"""
        nums = [2, 7, 11, 15]
        target = 9
        nums_copy = nums.copy()
        
        result1 = two_sum(nums, target)
        result2 = two_sum_brute_force(nums, target)
        
        # 原始数组应该保持不变
        self.assertEqual(nums, nums_copy)
        
        # 但两种实现的结果可能不同
        self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
        self.assertEqual(nums[result2[0]] + nums[result2[1]], target)


class TestTwoSumPerformance(unittest.TestCase):
    """性能测试"""
    
    def test_hash_map_performance(self):
        """测试哈希表方法的性能"""
        import time
        
        # 创建大数组
        nums = list(range(10000))
        target = 9999  # 0 + 9999
        
        start = time.time()
        result = two_sum(nums, target)
        elapsed = time.time() - start
        
        self.assertEqual(nums[result[0]] + nums[result[1]], target)
        self.assertLess(elapsed, 0.01)  # 应该很快
    
    def test_brute_force_performance(self):
        """测试暴力枚举方法的性能"""
        import time
        
        # 使用较小的数组，因为暴力枚举时间复杂度较高
        nums = list(range(1000))
        target = 999  # 0 + 999
        
        start = time.time()
        result = two_sum_brute_force(nums, target)
        elapsed = time.time() - start
        
        self.assertEqual(nums[result[0]] + nums[result[1]], target)
        self.assertLess(elapsed, 0.1)  # 应该能完成
    
    def test_performance_comparison(self):
        """比较两种方法的性能"""
        import time
        
        # 使用中等大小的数组
        nums = list(range(5000))
        target = 4999  # 0 + 4999
        
        # 测试哈希表方法
        start = time.time()
        result1 = two_sum(nums, target)
        hash_time = time.time() - start
        
        # 测试暴力枚举方法
        start = time.time()
        result2 = two_sum_brute_force(nums, target)
        brute_time = time.time() - start
        
        # 两种方法都应该返回正确结果
        self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
        self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
        
        # 哈希表方法应该比暴力枚举快（对于大数组）
        # 注意：由于暴力枚举需要O(n^2)时间，在5000个元素时会很慢
        # 所以这里不强制断言，因为暴力枚举可能在某些情况下也很快
        print(f"Hash map time: {hash_time:.4f}s")
        print(f"Brute force time: {brute_time:.4f}s")


class TestTwoSumComprehensive(unittest.TestCase):
    """综合测试"""
    
    def test_all_pairs_small_array(self):
        """测试小数组的所有可能目标值"""
        nums = [1, 2, 3, 4, 5]
        
        # 对于所有可能的配对
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                target = nums[i] + nums[j]
                
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_with_zero_elements(self):
        """测试包含0的数组"""
        test_cases = [
            ([0, 1, 2, 3], 3, [0, 3]),
            ([0, 0, 1, 2], 0, [0, 1]),
            ([0, 5, 10, 15], 15, [0, 3]),
            ([0, 0, 0, 0], 0, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            with self.subTest(nums=nums, target=target):
                result1 = two_sum(nums, target)
                result2 = two_sum_brute_force(nums, target)
                
                self.assertEqual(sorted(result1), sorted(expected))
                self.assertEqual(sorted(result2), sorted(expected))
                self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
                self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
    
    def test_very_large_array(self):
        """测试非常大的数组"""
        import random
        
        # 创建包含 10000 个元素的数组
        nums = [random.randint(-10**6, 10**6) for _ in range(10000)]
        
        # 选择两个随机索引
        idx1, idx2 = random.sample(range(len(nums)), 2)
        target = nums[idx1] + nums[idx2]
        
        # 使用哈希表方法（较快）
        result = two_sum(nums, target)
        
        # 验证结果
        self.assertEqual(nums[result[0]] + nums[result[1]], target)
        self.assertNotEqual(result[0], result[1])
        self.assertTrue(0 <= result[0] < len(nums))
        self.assertTrue(0 <= result[1] < len(nums))
    
    def test_random_target_validation(self):
        """测试随机目标值验证"""
        import random
        
        for _ in range(20):
            # 生成随机数组
            length = random.randint(2, 50)
            nums = [random.randint(-100, 100) for _ in range(length)]
            
            # 选择两个不同索引
            idx1, idx2 = random.sample(range(length), 2)
            target = nums[idx1] + nums[idx2]
            
            # 测试两种实现
            result1 = two_sum(nums, target)
            result2 = two_sum_brute_force(nums, target)
            
            # 验证结果都是有效的
            self.assertEqual(nums[result1[0]] + nums[result1[1]], target)
            self.assertEqual(nums[result2[0]] + nums[result2[1]], target)
            self.assertNotEqual(result1[0], result1[1])
            self.assertNotEqual(result2[0], result2[1])


if __name__ == '__main__':
    # 运行所有测试
    unittest.main(verbosity=2)