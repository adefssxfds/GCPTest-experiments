import unittest


# ==================== 题目解法：Kadane算法（贪心/DP） ====================
class Solution(object):
    def maxSubArray(self, nums):
        """
        Kadane算法：动态规划思想
        核心：currSum 表示以当前元素结尾的最大子数组和
        时间复杂度: O(n)
        空间复杂度: O(1)
        """
        if not nums:
            return 0

        currSum, result = nums[0], nums[0]

        for index in range(1, len(nums)):
            # 要么从当前元素重新开始，要么继续累加
            currSum = max(nums[index], currSum + nums[index])
            # 更新全局最大值
            result = max(result, currSum)

        return result


# ==================== 进阶解法：分治法 ====================
class SolutionDivideConquer(object):
    def maxSubArray(self, nums):
        """
        分治法解法
        时间复杂度: O(n log n)
        空间复杂度: O(log n) - 递归栈
        """
        if not nums:
            return 0
        
        def maxCrossingSum(nums, left, mid, right):
            """计算跨越中点的最大子数组和"""
            # 从中点向左扩展
            left_sum = float('-inf')
            curr_sum = 0
            for i in range(mid, left - 1, -1):
                curr_sum += nums[i]
                left_sum = max(left_sum, curr_sum)
            
            # 从中点向右扩展
            right_sum = float('-inf')
            curr_sum = 0
            for i in range(mid + 1, right + 1):
                curr_sum += nums[i]
                right_sum = max(right_sum, curr_sum)
            
            return left_sum + right_sum
        
        def maxSubArrayRecursive(nums, left, right):
            """递归求解"""
            if left == right:
                return nums[left]
            
            mid = (left + right) // 2
            
            # 三种情况取最大值：
            # 1. 最大子数组在左半部分
            # 2. 最大子数组在右半部分
            # 3. 最大子数组跨越中点
            left_max = maxSubArrayRecursive(nums, left, mid)
            right_max = maxSubArrayRecursive(nums, mid + 1, right)
            cross_max = maxCrossingSum(nums, left, mid, right)
            
            return max(left_max, right_max, cross_max)
        
        return maxSubArrayRecursive(nums, 0, len(nums) - 1)


# ==================== 测试代码 ====================
class TestMaxSubArray(unittest.TestCase):
    """最大子数组和 - 单元测试"""

    def setUp(self):
        self.solution = Solution()
        self.solution_dc = SolutionDivideConquer()

    def _test_both_solutions(self, nums, expected):
        """辅助方法：同时测试两种解法"""
        result1 = self.solution.maxSubArray(nums)
        result2 = self.solution_dc.maxSubArray(nums)
        self.assertEqual(result1, expected,
                        f"nums={nums} 时，期望 {expected}，实际 {result1}")
        self.assertEqual(result2, expected,
                        f"nums={nums} 时（分治法），期望 {expected}，实际 {result2}")
        self.assertEqual(result1, result2,
                        f"nums={nums} 时两种解法结果不一致")

    def test_example_1(self):
        """示例1: nums = [-2,1,-3,4,-1,2,1,-5,4] -> 6"""
        self._test_both_solutions([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6)

    def test_example_2(self):
        """示例2: nums = [1] -> 1"""
        self._test_both_solutions([1], 1)

    def test_example_3(self):
        """示例3: nums = [5,4,-1,7,8] -> 23"""
        self._test_both_solutions([5, 4, -1, 7, 8], 23)

    def test_single_negative(self):
        """单个负数"""
        self._test_both_solutions([-1], -1)

    def test_all_negative(self):
        """全部为负数"""
        self._test_both_solutions([-5, -3, -8, -2], -2)
        self._test_both_solutions([-1, -2, -3, -4, -5], -1)

    def test_all_positive(self):
        """全部为正数"""
        self._test_both_solutions([1, 2, 3, 4, 5], 15)
        self._test_both_solutions([5, 4, 3, 2, 1], 15)

    def test_mixed_positive_negative(self):
        """正负混合"""
        self._test_both_solutions([1, -2, 3, 5, -3, 2], 8)  # [3, 5]
        self._test_both_solutions([-1, 2, 3, -4, 5, 6], 11)  # [2, 3, -4, 5, 6] 或 [5, 6]

    def test_alternating_signs(self):
        """正负交替"""
        self._test_both_solutions([1, -1, 1, -1, 1], 1)
        self._test_both_solutions([-1, 1, -1, 1, -1], 1)

    def test_with_zeros(self):
        """包含零"""
        self._test_both_solutions([0, 0, 0, 0], 0)
        self._test_both_solutions([-1, 0, -2], 0)
        self._test_both_solutions([0, -1, 0, -2, 0], 0)

    def test_start_with_negative(self):
        """以负数开头"""
        self._test_both_solutions([-2, 1], 1)
        self._test_both_solutions([-3, 2, 3, -1, 4], 8)  # [2, 3, -1, 4]

    def test_end_with_negative(self):
        """以负数结尾"""
        self._test_both_solutions([1, 2, 3, -5], 6)
        self._test_both_solutions([4, -1, 2, 1, -5, 4], 6)  # [4, -1, 2, 1]

    def test_max_at_boundary(self):
        """最大值在边界"""
        self._test_both_solutions([10, -5, -3, -2], 10)  # 最大在开头
        self._test_both_solutions([-5, -3, -2, 10], 10)  # 最大在结尾

    def test_large_negative_then_positive(self):
        """大负数后接正数"""
        self._test_both_solutions([-100, 50, 60], 110)  # [50, 60]

    def test_long_array_all_same(self):
        """长数组，全部相同"""
        self._test_both_solutions([3] * 1000, 3000)
        self._test_both_solutions([-3] * 1000, -3)

    def test_long_array_mixed(self):
        """长数组，混合正负"""
        nums = [1, -1] * 500  # [1, -1, 1, -1, ...]
        self._test_both_solutions(nums, 1)

    def test_consecutive_negatives_in_middle(self):
        """中间有连续负数"""
        self._test_both_solutions([2, 3, -5, -2, 4, 6], 10)  # [4, 6] 或 [2, 3, -5, -2, 4, 6]

    def test_entire_array_is_answer(self):
        """整个数组就是最大子数组"""
        self._test_both_solutions([1, 2, 3, 4], 10)
        self._test_both_solutions([-1, 5, -2, 3, -1], 5)  # 实际是 [5]

    def test_two_elements(self):
        """两个元素的各种情况"""
        self._test_both_solutions([1, 2], 3)
        self._test_both_solutions([-1, 2], 2)
        self._test_both_solutions([2, -1], 2)
        self._test_both_solutions([-2, -1], -1)

    def test_three_elements(self):
        """三个元素的各种情况"""
        self._test_both_solutions([-1, 2, 3], 5)
        self._test_both_solutions([3, -1, 2], 4)
        self._test_both_solutions([2, 3, -1], 5)
        self._test_both_solutions([-3, -1, -2], -1)

    def test_consistency_between_solutions(self):
        """验证两种解法在所有测试用例上结果一致"""
        test_cases = [
            [-2, 1, -3, 4, -1, 2, 1, -5, 4],
            [1], [5, 4, -1, 7, 8],
            [-1], [-5, -3, -8, -2],
            [1, 2, 3, 4, 5],
            [1, -2, 3, 5, -3, 2],
            [0, 0, 0, 0],
            [-1, 0, -2],
            [10, -5, -3, -2],
            [3] * 100,
            [1, -1] * 50
        ]
        for nums in test_cases:
            with self.subTest(nums=nums):
                result1 = self.solution.maxSubArray(nums)
                result2 = self.solution_dc.maxSubArray(nums)
                self.assertEqual(result1, result2)


# ==================== 辅助函数：用于手动验证和演示 ====================
def demo_max_subarray(nums):
    """演示最大子数组和"""
    solution = Solution()
    result = solution.maxSubArray(nums)
    
    print(f"\n输入: nums = {nums}")
    print("-" * 50)
    print(f"最大子数组和: {result}")
    print("-" * 50)


if __name__ == "__main__":
    # 运行单元测试
    unittest.main(verbosity=2)
    
    # 可选：演示
    # demo_max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    # demo_max_subarray([1])
    # demo_max_subarray([5, 4, -1, 7, 8])