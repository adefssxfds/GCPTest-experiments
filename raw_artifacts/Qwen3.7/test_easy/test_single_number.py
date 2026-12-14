import unittest
from typing import List, Set
from collections import Counter


def single_number(nums: List[int]) -> int:
    """
    异或解法（最优解）
    利用异或性质：a ^ a = 0, a ^ 0 = a, 异或满足交换律和结合律
    时间复杂度: O(n)
    空间复杂度: O(1)
    """
    result = 0
    for num in nums:
        result ^= num
    return result


def single_number_hash_set(nums: List[int]) -> int:
    """
    哈希集合解法
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    seen: Set[int] = set()
    for num in nums:
        if num in seen:
            seen.remove(num)
        else:
            seen.add(num)
    return seen.pop()


def single_number_counter(nums: List[int]) -> int:
    """
    Counter计数解法
    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    count = Counter(nums)
    for num, freq in count.items():
        if freq == 1:
            return num
    raise ValueError("No single number found")


def single_number_sum_trick(nums: List[int]) -> int:
    """
    求和技巧解法：2 * sum(唯一元素) - sum(所有元素) = 单独元素
    时间复杂度: O(n)
    空间复杂度: O(n) - set去重需要额外空间
    """
    unique_nums = set(nums)
    return 2 * sum(unique_nums) - sum(nums)


def single_number_sorting(nums: List[int]) -> int:
    """
    排序解法：排序后成对比较
    时间复杂度: O(n log n)
    空间复杂度: O(1) 或 O(n) 取决于排序实现
    """
    nums.sort()
    for i in range(0, len(nums) - 1, 2):
        if nums[i] != nums[i + 1]:
            return nums[i]
    return nums[-1]


class TestSingleNumber(unittest.TestCase):
    
    def setUp(self):
        """定义测试用例：(数组, 期望输出, 说明)"""
        self.test_cases = [
            # (nums, expected, description)
            ([2, 2, 1], 1, "题目示例1"),
            ([4, 1, 2, 1, 2], 4, "题目示例2"),
            ([1], 1, "题目示例3 - 单元素"),
            ([1, 1, 2, 2, 3, 3, 4], 4, "单独元素在末尾"),
            ([5, 1, 1, 2, 2], 5, "单独元素在开头"),
            ([1, 2, 1, 3, 2], 3, "单独元素在中间"),
            ([-1, -1, 2], 2, "包含负数 - 单独元素为正"),
            ([-2, -2, -3], -3, "全负数"),
            ([0, 0, 1], 1, "包含0"),
            ([1000, 1000, 2000], 2000, "较大数值"),
            ([-30000, -30000, 30000], 30000, "边界值测试"),
            ([1, 1, 2, 2, 3, 3, 4, 4, 5], 5, "多对重复 + 一个单独"),
            ([9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 7, 8], 9, "乱序数组"),
        ]
    
    def _run_test_for_method(self, method):
        """辅助方法：对指定函数运行所有测试用例"""
        for nums, expected, description in self.test_cases:
            with self.subTest(method=method.__name__, nums=nums, description=description):
                # 创建副本，防止排序解法修改原数组影响后续测试
                nums_copy = nums[:]
                result = method(nums_copy)
                self.assertEqual(
                    result, expected,
                    f"nums={nums} ({description})，期望 {expected}，实际 {result}"
                )
    
    def test_single_number_xor(self):
        """测试异或解法（最优解）"""
        self._run_test_for_method(single_number)
    
    def test_single_number_hash_set(self):
        """测试哈希集合解法"""
        self._run_test_for_method(single_number_hash_set)
    
    def test_single_number_counter(self):
        """测试Counter解法"""
        self._run_test_for_method(single_number_counter)
    
    def test_single_number_sum_trick(self):
        """测试求和技巧解法"""
        self._run_test_for_method(single_number_sum_trick)
    
    def test_single_number_sorting(self):
        """测试排序解法"""
        self._run_test_for_method(single_number_number_sorting)
    
    def test_all_methods_consistency(self):
        """验证所有方法对所有用例输出一致"""
        methods = [
            single_number,
            single_number_hash_set,
            single_number_counter,
            single_number_sum_trick,
            single_number_sorting,
        ]
        
        for nums, expected, description in self.test_cases:
            with self.subTest(nums=nums, description=description):
                nums_copy = nums[:]
                results = [method(nums_copy[:]) for method in methods]
                # 所有方法结果应该一致
                self.assertEqual(len(set(results)), 1, f"方法输出不一致: {results}")
                # 结果应该等于期望值
                self.assertEqual(results[0], expected)
    
    def test_single_element_array(self):
        """测试只有一个元素的数组"""
        self.assertEqual(single_number([42]), 42)
        self.assertEqual(single_number_hash_set([42]), 42)
        self.assertEqual(single_number_counter([42]), 42)
        self.assertEqual(single_number_sum_trick([42]), 42)
        self.assertEqual(single_number_sorting([42]), 42)
    
    def test_single_at_various_positions(self):
        """测试单独元素在不同位置"""
        test_cases = [
            ([1, 2, 2, 3, 3], 1, "开头"),
            ([1, 1, 2, 3, 3], 2, "中间"),
            ([1, 1, 2, 2, 3], 3, "末尾"),
        ]
        
        for nums, expected, pos in test_cases:
            with self.subTest(position=pos):
                self.assertEqual(single_number(nums), expected)
    
    def test_with_negative_numbers(self):
        """测试包含负数的情况"""
        self.assertEqual(single_number([-1, -1, -2]), -2)
        self.assertEqual(single_number([-5, 3, 3]), -5)
        self.assertEqual(single_number([0, -1, 0]), -1)
    
    def test_large_array(self):
        """测试大数组性能"""
        import time
        
        # 构造一个大数组：1到5000各出现两次，加上一个单独元素9999
        nums = []
        for i in range(1, 5001):
            nums.append(i)
            nums.append(i)
        nums.append(9999)
        
        # 打乱顺序
        import random
        random.seed(42)  # 固定随机种子保证可重复
        random.shuffle(nums)
        
        methods = [single_number, single_number_hash_set, single_number_counter]
        
        for method in methods:
            with self.subTest(method=method.__name__):
                start = time.time()
                result = method(nums[:])  # 传副本
                elapsed = time.time() - start
                self.assertEqual(result, 9999)
                self.assertLess(elapsed, 1.0)  # 1秒内完成
    
    def test_xor_properties(self):
        """验证异或解法的数学性质"""
        # a ^ a = 0
        self.assertEqual(5 ^ 5, 0)
        # a ^ 0 = a
        self.assertEqual(5 ^ 0, 5)
        # 交换律: a ^ b = b ^ a
        self.assertEqual(5 ^ 3, 3 ^ 5)
        # 结合律: (a ^ b) ^ c = a ^ (b ^ c)
        self.assertEqual((5 ^ 3) ^ 7, 5 ^ (3 ^ 7))
        # 整体验证: 成对异或结果为0，最后剩下单独元素
        nums = [4, 1, 2, 1, 2]
        result = 0
        for num in nums:
            result ^= num
        self.assertEqual(result, 4)
    
    def test_no_modification_of_input(self):
        """验证异或解法不会修改输入数组"""
        nums = [4, 1, 2, 1, 2]
        nums_copy = nums[:]
        single_number(nums_copy)
        self.assertEqual(nums_copy, nums)
    
    def test_sorting_modifies_input(self):
        """验证排序解法会修改输入数组（这是预期行为）"""
        nums = [4, 1, 2, 1, 2]
        nums_copy = nums[:]
        single_number_sorting(nums_copy)
        # 排序后数组应该被修改
        self.assertNotEqual(nums_copy, nums)
        self.assertEqual(nums_copy, sorted(nums))


if __name__ == "__main__":
    unittest.main(verbosity=2)