import unittest
from typing import Callable


# ==================== 全局变量：用于模拟 isBadVersion API ====================
# 在实际的 LeetCode 环境中，isBadVersion 是由系统提供的 API
# 这里我们通过一个全局变量来模拟它
_bad_version = 1


def is_bad_version(version: int) -> bool:
    """
    模拟 LeetCode 的 isBadVersion API。
    如果 version >= _bad_version，则返回 True（表示是坏版本）。
    """
    return version >= _bad_version


def set_bad_version(bad: int):
    """设置第一个坏版本（用于测试）"""
    global _bad_version
    _bad_version = bad


def get_bad_version() -> int:
    """获取当前设置的第一个坏版本"""
    return _bad_version


def reset_bad_version():
    """重置坏版本"""
    global _bad_version
    _bad_version = 1


# ==================== 解法一：标准二分查找（左闭右开区间） ====================
def first_bad_version(n: int) -> int:
    """
    使用二分查找找到第一个坏版本。
    时间复杂度: O(log n)
    空间复杂度: O(1)
    
    核心思想：
    - 如果 mid 是坏版本，那么第一个坏版本可能是 mid 或在 mid 左侧
    - 如果 mid 是好版本，那么第一个坏版本一定在 mid 右侧
    """
    left, right = 1, n
    
    while left < right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if is_bad_version(mid):
            right = mid  # mid could be the first bad version
        else:
            left = mid + 1  # mid is good, so first bad is after mid
    
    return left


# ==================== 解法二：二分查找（记录答案） ====================
def first_bad_version_alternative(n: int) -> int:
    """
    使用二分查找，额外用一个变量记录当前找到的第一个坏版本。
    时间复杂度: O(log n)
    空间复杂度: O(1)
    """
    left, right = 1, n
    first_bad = n
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if is_bad_version(mid):
            first_bad = mid
            right = mid - 1
        else:
            left = mid + 1
    
    return first_bad


# ==================== 测试代码 ====================
class TestFirstBadVersion(unittest.TestCase):
    """第一个错误版本（First Bad Version）单元测试"""
    
    def setUp(self):
        """每个测试用例执行前重置坏版本"""
        reset_bad_version()
    
    def _run_test_for_method(self, method: Callable[[int], int], n: int, bad: int):
        """辅助方法：运行单个测试用例"""
        set_bad_version(bad)
        result = method(n)
        self.assertEqual(result, bad, 
                        f"n={n}, bad={bad} 时，期望 {bad}，实际 {result}")
    
    def _test_method_with_cases(self, method: Callable[[int], int]):
        """对指定方法运行所有测试用例"""
        test_cases = [
            # (n, bad, 描述)
            (5, 4, "题目示例1"),
            (1, 1, "题目示例2：只有一个版本且是坏的"),
            (5, 1, "第一个版本就是坏的"),
            (5, 5, "最后一个版本是第一个坏的"),
            (10, 3, "中等规模，中间位置"),
            (100, 1, "大规模，第一个是坏的"),
            (100, 100, "大规模，最后一个是坏的"),
            (100, 50, "大规模，正中间"),
            (1000, 123, "更大规模，随机位置"),
            (1000, 888, "更大规模，靠后位置"),
            (10000, 1, "最大规模边界，第一个是坏的"),
            (10000, 10000, "最大规模边界，最后一个是坏的"),
            (10000, 5000, "最大规模，中间"),
            (2, 1, "最小非平凡情况：两个版本，第一个坏"),
            (2, 2, "最小非平凡情况：两个版本，第二个坏"),
            (3, 2, "三个版本，中间是第一个坏的"),
        ]
        
        for n, bad, description in test_cases:
            with self.subTest(method=method.__name__, n=n, bad=bad, description=description):
                self._run_test_for_method(method, n, bad)
    
    def test_standard_solution(self):
        """测试标准二分查找解法"""
        self._test_method_with_cases(first_bad_version)
    
    def test_alternative_solution(self):
        """测试记录答案的二分查找解法"""
        self._test_method_with_cases(first_bad_version_alternative)
    
    def test_both_methods_consistency(self):
        """验证两种方法对所有测试用例输出一致"""
        test_cases = [
            (5, 4), (1, 1), (5, 1), (5, 5), (10, 3),
            (100, 50), (1000, 123), (10000, 5000), (2, 1), (2, 2)
        ]
        
        for n, bad in test_cases:
            with self.subTest(n=n, bad=bad):
                set_bad_version(bad)
                result1 = first_bad_version(n)
                result2 = first_bad_version_alternative(n)
                self.assertEqual(result1, result2,
                               f"n={n}, bad={bad} 时两种方法结果不一致")
                self.assertEqual(result1, bad)
    
    def test_example_1(self):
        """测试题目示例1"""
        set_bad_version(4)
        self.assertEqual(first_bad_version(5), 4)
        self.assertEqual(first_bad_version_alternative(5), 4)
    
    def test_example_2(self):
        """测试题目示例2"""
        set_bad_version(1)
        self.assertEqual(first_bad_version(1), 1)
        self.assertEqual(first_bad_version_alternative(1), 1)
    
    def test_first_version_is_bad(self):
        """测试第一个版本就是坏的情况"""
        set_bad_version(1)
        for n in [1, 5, 10, 100]:
            with self.subTest(n=n):
                self.assertEqual(first_bad_version(n), 1)
                self.assertEqual(first_bad_version_alternative(n), 1)
    
    def test_last_version_is_first_bad(self):
        """测试最后一个版本才是第一个坏的情况"""
        set_bad_version(10)
        self.assertEqual(first_bad_version(10), 10)
        self.assertEqual(first_bad_version_alternative(10), 10)
    
    def test_all_versions_bad(self):
        """测试所有版本都是坏的情况（bad=1）"""
        set_bad_version(1)
        n = 100
        result = first_bad_version(n)
        self.assertEqual(result, 1)
        # 验证所有版本确实都是坏的
        for v in range(1, n + 1):
            self.assertTrue(is_bad_version(v))
    
    def test_only_last_bad(self):
        """测试只有最后一个版本是坏的情况"""
        n = 100
        set_bad_version(n)
        result = first_bad_version(n)
        self.assertEqual(result, n)
        # 验证前n-1个版本是好的，第n个是坏的
        for v in range(1, n):
            self.assertFalse(is_bad_version(v))
        self.assertTrue(is_bad_version(n))
    
    def test_binary_search_correctness(self):
        """验证二分查找的正确性：每次调用都在缩小范围"""
        n = 100
        bad = 37
        set_bad_version(bad)
        
        # 手动模拟二分过程，验证逻辑正确
        left, right = 1, n
        calls = 0
        
        while left < right:
            mid = left + (right - left) // 2
            calls += 1
            
            if is_bad_version(mid):
                right = mid
            else:
                left = mid + 1
        
        self.assertEqual(left, bad)
        # 验证调用次数是 O(log n)
        self.assertLessEqual(calls, 7)  # log2(100) ≈ 6.64
    
    def test_no_overflow(self):
        """验证使用 left + (right - left) // 2 不会溢出"""
        # 即使 n 很大，也不会溢出
        n = 2 ** 31 - 1  # 接近 32 位整数上限
        bad = n // 2
        set_bad_version(bad)
        
        # 由于 n 太大，我们只测试逻辑正确性（不实际运行完整二分）
        # 这里验证 mid 的计算方式
        left, right = 1, n
        mid = left + (right - left) // 2
        self.assertEqual(mid, n // 2)
        self.assertLess(mid, n)  # 确保不会等于 right 导致死循环
    
    def test_is_bad_version_api_calls(self):
        """验证 API 调用次数被最小化（二分查找特性）"""
        class APICallCounter:
            def __init__(self, bad):
                self.bad = bad
                self.calls = 0
            
            def is_bad(self, version):
                self.calls += 1
                return version >= self.bad
        
        test_cases = [(100, 50), (1000, 123), (10000, 5000)]
        
        for n, bad in test_cases:
            counter = APICallCounter(bad)
            
            # 临时替换 is_bad_version
            global is_bad_version
            original_api = is_bad_version
            is_bad_version = counter.is_bad
            
            # 运行算法
            result = first_bad_version(n)
            
            # 恢复原始 API
            is_bad_version = original_api
            
            self.assertEqual(result, bad)
            # 验证调用次数是 O(log n)
            max_expected_calls = 20  # 对于 n=10000，log2(10000) ≈ 13.3
            self.assertLessEqual(counter.calls, max_expected_calls,
                               f"n={n} 时 API 调用次数 {counter.calls} 过多")
    
    def test_edge_case_n_equals_1_bad_equals_1(self):
        """测试 n=1 且 bad=1 的边界情况"""
        set_bad_version(1)
        self.assertEqual(first_bad_version(1), 1)
    
    def test_edge_case_n_equals_2_bad_equals_1(self):
        """测试 n=2 且 bad=1 的边界情况"""
        set_bad_version(1)
        self.assertEqual(first_bad_version(2), 1)
    
    def test_edge_case_n_equals_2_bad_equals_2(self):
        """测试 n=2 且 bad=2 的边界情况"""
        set_bad_version(2)
        self.assertEqual(first_bad_version(2), 2)
    
    def test_large_n_with_various_bad_positions(self):
        """测试大 n 值下不同坏版本位置"""
        n = 10000
        positions = [1, 100, 500, 1000, 5000, 9000, 9999, 10000]
        
        for bad in positions:
            with self.subTest(n=n, bad=bad):
                set_bad_version(bad)
                self.assertEqual(first_bad_version(n), bad)
                self.assertEqual(first_bad_version_alternative(n), bad)


# ==================== 辅助函数：用于手动验证和演示 ====================
def demo_first_bad_version(n: int, bad: int):
    """演示二分查找过程"""
    set_bad_version(bad)
    print(f"\n演示: n={n}, 第一个坏版本={bad}")
    print("-" * 40)
    
    left, right = 1, n
    step = 0
    
    while left < right:
        mid = left + (right - left) // 2
        step += 1
        is_bad = is_bad_version(mid)
        print(f"步骤 {step}: left={left}, right={right}, mid={mid}, "
              f"isBadVersion({mid})={is_bad}")
        
        if is_bad:
            right = mid
        else:
            left = mid + 1
    
    print(f"结果: 第一个坏版本是 {left}")
    print("-" * 40)


if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)
    
    # 可选：演示二分查找过程
    # demo_first_bad_version(10, 7)