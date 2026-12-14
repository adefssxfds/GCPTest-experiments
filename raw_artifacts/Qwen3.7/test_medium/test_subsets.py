import unittest


class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = [[]]
        for num in nums:
            for j in range(len(result)):
                result.append(result[j] + [num])
        return result


class TestSubsets(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertSubsetsEqual(self, result, expected):
        """
        辅助方法：比较两个子集列表是否相等（不考虑顺序）
        将每个子集排序后转为 tuple，再放入 set 中比较
        """
        result_set = set(tuple(sorted(subset)) for subset in result)
        expected_set = set(tuple(sorted(subset)) for subset in expected)
        self.assertEqual(result_set, expected_set,
                        f"Expected: {expected}, Got: {result}")

    def test_example_1(self):
        """测试示例1"""
        nums = [1, 2, 3]
        expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        result = self.solution.subsets(nums)
        self.assertSubsetsEqual(result, expected)
        self.assertEqual(len(result), 8)  # 2^3 = 8

    def test_example_2(self):
        """测试示例2"""
        nums = [0]
        expected = [[], [0]]
        result = self.solution.subsets(nums)
        self.assertSubsetsEqual(result, expected)
        self.assertEqual(len(result), 2)  # 2^1 = 2

    def test_single_element_positive(self):
        """测试单元素正数"""
        nums = [5]
        expected = [[], [5]]
        result = self.solution.subsets(nums)
        self.assertSubsetsEqual(result, expected)

    def test_single_element_negative(self):
        """测试单元素负数"""
        nums = [-3]
        expected = [[], [-3]]
        result = self.solution.subsets(nums)
        self.assertSubsetsEqual(result, expected)

    def test_two_elements(self):
        """测试两元素数组"""
        nums = [1, 2]
        expected = [[], [1], [2], [1, 2]]
        result = self.solution.subsets(nums)
        self.assertSubsetsEqual(result, expected)
        self.assertEqual(len(result), 4)  # 2^2 = 4

    def test_three_elements_unsorted_input(self):
        """测试三元素（输入未排序，验证结果包含所有子集）"""
        nums = [3, 1, 2]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 8)  # 2^3 = 8
        # 验证包含空集
        self.assertIn([], result)
        # 验证包含所有单元素子集
        self.assertIn([3], result)
        self.assertIn([1], result)
        self.assertIn([2], result)
        # 验证包含完整集合
        self.assertIn([3, 1, 2], result)

    def test_four_elements(self):
        """测试四元素数组"""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 16)  # 2^4 = 16

    def test_five_elements(self):
        """测试五元素数组"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 32)  # 2^5 = 32

    def test_with_negative_numbers(self):
        """测试包含负数的数组"""
        nums = [-1, 0, 1]
        expected = [[], [-1], [0], [-1, 0], [1], [-1, 1], [0, 1], [-1, 0, 1]]
        result = self.solution.subsets(nums)
        self.assertSubsetsEqual(result, expected)
        self.assertEqual(len(result), 8)

    def test_all_negative_numbers(self):
        """测试全负数数组"""
        nums = [-3, -2, -1]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 8)
        self.assertIn([], result)
        self.assertIn([-3], result)
        self.assertIn([-2], result)
        self.assertIn([-1], result)
        self.assertIn([-3, -2, -1], result)

    def test_no_duplicate_subsets(self):
        """测试结果中无重复子集"""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        # 将所有子集转为tuple放入set，检查是否有重复
        result_as_set = set(tuple(subset) for subset in result)
        self.assertEqual(len(result), len(result_as_set),
                        "Result contains duplicate subsets!")

    def test_empty_subset_exists(self):
        """测试空子集一定存在"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)
        self.assertIn([], result)

    def test_full_subset_exists(self):
        """测试完整集合一定存在"""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        self.assertIn([1, 2, 3], result)

    def test_max_size(self):
        """测试最大尺寸（10个元素）"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 1024)  # 2^10 = 1024

    def test_max_size_with_negatives(self):
        """测试最大尺寸包含负数"""
        nums = [-5, -3, -1, 0, 1, 3, 5, 7, 9, 10]
        result = self.solution.subsets(nums)
        self.assertEqual(len(result), 1024)

    def test_subsets_are_independent(self):
        """测试返回的子集之间相互独立（修改一个不影响其他）"""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        # 修改其中一个子集
        result[0].append(999)
        # 其他子集不应受到影响
        for i, subset in enumerate(result):
            if i != 0:
                self.assertNotIn(999, subset)


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Subsets (幂集) 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [1, 2, 3],
        [0],
        [-1, 0, 1],
        [1, 2],
        [5, 3, 1],
    ]

    for nums in test_cases:
        result = solution.subsets(nums)
        print(f"输入: {nums}")
        print(f"输出: {result}")
        print(f"子集数量: {len(result)} (期望: {2 ** len(nums)})")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)