import unittest


class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()

        if (len(nums) >= 3) and (nums[0] == nums[len(nums) - 1]) and (nums[0] == 0):
            return [[0, 0, 0]]

        result = []
        for index in range(len(nums) - 1):
            left = index + 1
            right = len(nums) - 1

            while left < right:
                currSum = nums[index] + nums[left] + nums[right]
                if currSum == 0:
                    result.append([nums[index], nums[left], nums[right]])
                    left += 1
                    right -= 1
                elif currSum < 0:
                    left += 1
                else:
                    right -= 1
        return [list(t) for t in set(tuple(element) for element in result)]


class TestThreeSum(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertThreeSum(self, nums, expected):
        """辅助方法：验证 threeSum 结果（不考虑顺序）"""
        result = self.solution.threeSum(nums)
        # 将结果和期望都转换为排序后的元组集合，便于比较
        result_set = set(tuple(sorted(triplet)) for triplet in result)
        expected_set = set(tuple(sorted(triplet)) for triplet in expected)
        self.assertEqual(result_set, expected_set,
                        f"Input: nums={nums}\n"
                        f"Expected: {expected}\n"
                        f"Got: {result}")

    def test_example_1(self):
        """测试示例1"""
        nums = [-1, 0, 1, 2, -1, -4]
        expected = [[-1, -1, 2], [-1, 0, 1]]
        self.assertThreeSum(nums, expected)

    def test_example_2(self):
        """测试示例2"""
        nums = [0, 1, 1]
        expected = []
        self.assertThreeSum(nums, expected)

    def test_example_3(self):
        """测试示例3"""
        nums = [0, 0, 0]
        expected = [[0, 0, 0]]
        self.assertThreeSum(nums, expected)

    def test_min_length_no_solution(self):
        """测试最小长度且无解"""
        nums = [1, 2, 3]
        expected = []
        self.assertThreeSum(nums, expected)

    def test_min_length_with_solution(self):
        """测试最小长度且有解"""
        nums = [-1, 0, 1]
        expected = [[-1, 0, 1]]
        self.assertThreeSum(nums, expected)

    def test_all_zeros(self):
        """测试全零数组（多个零）"""
        nums = [0, 0, 0, 0, 0]
        expected = [[0, 0, 0]]
        self.assertThreeSum(nums, expected)

    def test_all_positive(self):
        """测试全正数（无解）"""
        nums = [1, 2, 3, 4, 5]
        expected = []
        self.assertThreeSum(nums, expected)

    def test_all_negative(self):
        """测试全负数（无解）"""
        nums = [-5, -4, -3, -2, -1]
        expected = []
        self.assertThreeSum(nums, expected)

    def test_multiple_solutions(self):
        """测试多个解的情况"""
        nums = [-2, 0, 1, 1, 2]
        # [-2, 0, 2], [-2, 1, 1]
        expected = [[-2, 0, 2], [-2, 1, 1]]
        self.assertThreeSum(nums, expected)

    def test_with_duplicates(self):
        """测试包含大量重复元素"""
        nums = [-1, -1, -1, 0, 0, 0, 1, 1, 1]
        # [-1, 0, 1], [-1, -1, 2] 不存在2, 所以只有 [-1, 0, 1]
        expected = [[-1, 0, 1]]
        self.assertThreeSum(nums, expected)

    def test_symmetric_array(self):
        """测试对称数组"""
        nums = [-3, -2, -1, 0, 1, 2, 3]
        # [-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-2, 1, 1] 不存在两个1, [-1, 0, 1]
        expected = [[-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]
        self.assertThreeSum(nums, expected)

    def test_no_duplicate_triplets(self):
        """测试不会产生重复三元组"""
        nums = [-2, -2, 0, 0, 2, 2]
        # 可能有多个 [-2, 0, 2] 的组合，但结果只能有一个
        expected = [[-2, 0, 2]]
        self.assertThreeSum(nums, expected)

    def test_large_numbers(self):
        """测试大数值"""
        nums = [-100000, 0, 100000, 50000, -50000]
        expected = [[-100000, 0, 100000], [-50000, 0, 50000]]
        self.assertThreeSum(nums, expected)

    def test_mixed_with_zeros(self):
        """测试混合正负数含多个零"""
        nums = [-1, 0, 0, 0, 1]
        expected = [[-1, 0, 1], [0, 0, 0]]
        self.assertThreeSum(nums, expected)

    def test_single_solution_with_duplicates(self):
        """测试唯一解但输入有重复"""
        nums = [-1, -1, 2, 2, 2]
        expected = [[-1, -1, 2]]
        self.assertThreeSum(nums, expected)

    def test_result_is_list_of_lists(self):
        """测试返回类型是列表的列表"""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        self.assertIsInstance(result, list)
        if result:
            self.assertIsInstance(result[0], list)

    def test_empty_result_is_empty_list(self):
        """测试无解时返回空列表"""
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        self.assertEqual(result, [])


def print_triplets(triplets, label=""):
    """辅助函数：格式化打印三元组"""
    if not triplets:
        print(f"{label}[]")
    else:
        print(f"{label}[")
        for triplet in triplets:
            print(f"  {triplet}")
        print("]")


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Three Sum (三数之和为0) 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [-1, 0, 1, 2, -1, -4],
        [0, 1, 1],
        [0, 0, 0],
        [-2, 0, 1, 1, 2],
        [-3, -2, -1, 0, 1, 2, 3],
    ]

    for nums in test_cases:
        print(f"输入数组: {nums}")
        result = solution.threeSum(nums)
        print_triplets(result, "结果: ")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)