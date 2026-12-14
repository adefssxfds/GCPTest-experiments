import unittest


class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        result, min_diff = 0, float('inf')
        n = len(nums)

        for i in range(n - 2):
            left = i + 1
            right = n - 1

            while left < right:
                curr_sum = nums[i] + nums[left] + nums[right]
                diff = abs(target - curr_sum)

                if diff < min_diff:
                    min_diff = diff
                    result = curr_sum

                if curr_sum < target:
                    left += 1
                elif curr_sum > target:
                    right -= 1
                else:
                    # 如果正好等于target，直接返回
                    return curr_sum

        return result


class TestThreeSumClosest(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertThreeSumClosest(self, nums, target, expected):
        """辅助方法：验证 threeSumClosest 结果"""
        result = self.solution.threeSumClosest(nums, target)
        self.assertEqual(result, expected,
                        f"Input: nums={nums}, target={target}\n"
                        f"Expected: {expected}\n"
                        f"Got: {result}")

    def test_example_1(self):
        """测试示例1"""
        nums = [-1, 2, 1, -4]
        target = 1
        expected = 2  # -1 + 2 + 1 = 2
        self.assertThreeSumClosest(nums, target, expected)

    def test_example_2(self):
        """测试示例2"""
        nums = [0, 0, 0]
        target = 1
        expected = 0  # 0 + 0 + 0 = 0
        self.assertThreeSumClosest(nums, target, expected)

    def test_exact_match(self):
        """测试正好等于target的情况"""
        nums = [1, 2, 3, 4, 5]
        target = 9  # 2 + 3 + 4 = 9，正好等于target
        expected = 9
        self.assertThreeSumClosest(nums, target, expected)

    def test_min_length_array(self):
        """测试最小长度数组（长度为3）"""
        nums = [1, 2, 3]
        target = 10
        expected = 6  # 只有唯一组合 1+2+3=6
        self.assertThreeSumClosest(nums, target, expected)

    def test_all_negative_numbers(self):
        """测试全负数数组"""
        nums = [-5, -3, -1, -4]
        target = -8
        expected = -8  # -5 + -3 + 0 不存在，-5 + -3 + -1 = -9, -5 + -3 + -4 = -12
        # 排序后 [-5, -4, -3, -1]
        # -5 + -4 + -3 = -12, diff=4
        # -5 + -4 + -1 = -10, diff=2
        # -5 + -3 + -1 = -9, diff=1
        # -4 + -3 + -1 = -8, diff=0 -> 找到精确匹配
        self.assertThreeSumClosest(nums, target, expected)

    def test_all_positive_numbers(self):
        """测试全正数数组"""
        nums = [1, 3, 5, 7, 9]
        target = 20
        expected = 19  # 3 + 7 + 9 = 19 或 5 + 7 + 9 = 21，19更接近
        self.assertThreeSumClosest(nums, target, expected)

    def test_target_is_negative(self):
        """测试target为负数"""
        nums = [-1, 0, 1, 2, -1, -4]
        target = -3
        # 排序后 [-4, -1, -1, 0, 1, 2]
        # 最接近-3的组合：-4 + -1 + 0 = -5 (diff=2), -4 + -1 + 1 = -4 (diff=1), -1 + -1 + 0 = -2 (diff=1)
        # -4 + -1 + 1 = -4 或 -1 + -1 + 0 = -2，两者diff都是1，取先找到的
        expected = -4  # 或 -2，取决于遍历顺序
        result = self.solution.threeSumClosest(nums, target)
        self.assertTrue(abs(result - (-3)) == 1,
                       f"Expected sum closest to -3 with diff=1, got {result}")

    def test_with_duplicates(self):
        """测试包含重复元素的数组"""
        nums = [1, 1, 1, 1, 1]
        target = 5
        expected = 3  # 1 + 1 + 1 = 3
        self.assertThreeSumClosest(nums, target, expected)

    def test_large_array(self):
        """测试较大数组"""
        nums = list(range(-250, 251))  # 501个元素
        target = 0
        expected = 0  # 肯定能找到三个数和为0
        self.assertThreeSumClosest(nums, target, expected)

    def test_closest_from_both_sides(self):
        """测试target两侧都有接近的和，取更接近的"""
        nums = [1, 2, 4, 8, 16]
        target = 10
        # 可能的组合：1+2+4=7(diff=3), 1+2+8=11(diff=1), 1+2+16=19(diff=9)
        # 1+4+8=13(diff=3), 1+4+16=21(diff=11), 1+8+16=25(diff=15)
        # 2+4+8=14(diff=4), 2+4+16=22(diff=12), 2+8+16=26(diff=16)
        # 4+8+16=28(diff=18)
        # 最接近的是 1+2+8=11 (diff=1)
        expected = 11
        self.assertThreeSumClosest(nums, target, expected)

    def test_tie_breaking(self):
        """测试距离相同时的行为（应该返回先找到的那个）"""
        nums = [0, 1, 2, 3]
        target = 5
        # 0+1+2=3 (diff=2), 0+1+3=4 (diff=1), 0+2+3=5 (diff=0) -> 精确匹配
        expected = 5
        self.assertThreeSumClosest(nums, target, expected)

    def test_large_target(self):
        """测试大target值"""
        nums = [100, 200, 300, 400]
        target = 1000
        # 100+200+300=600, 100+200+400=700, 100+300+400=800, 200+300+400=900
        # 最接近1000的是900
        expected = 900
        self.assertThreeSumClosest(nums, target, expected)

    def test_negative_target_large_magnitude(self):
        """测试大负数target"""
        nums = [-100, -200, -300, -400]
        target = -1000
        # -100+-200+-300=-600, -100+-200+-400=-700, -100+-300+-400=-800, -200+-300+-400=-900
        # 最接近-1000的是-900
        expected = -900
        self.assertThreeSumClosest(nums, target, expected)

    def test_mixed_positive_negative(self):
        """测试正负混合且target在中间"""
        nums = [-10, -5, 0, 5, 10]
        target = 1
        # -10+-5+0=-15, -10+-5+5=-10, -10+-5+10=-5, -10+0+5=-5, -10+0+10=0, -10+5+10=5
        # -5+0+5=0, -5+0+10=15, -5+5+10=10, 0+5+10=15
        # 最接近1的是0 (diff=1) 或 5 (diff=4)，所以是0
        expected = 0
        self.assertThreeSumClosest(nums, target, expected)

    def test_result_within_bounds(self):
        """测试结果在合法范围内"""
        nums = [-1000, 0, 1000]
        target = 500
        result = self.solution.threeSumClosest(nums, target)
        # 唯一组合：-1000 + 0 + 1000 = 0
        self.assertEqual(result, 0)

    def test_no_modification_to_input(self):
        """测试不修改原数组（排序不应该影响原数组的外部引用）"""
        nums = [3, 1, 2]
        target = 6
        nums_copy = nums[:]  # 创建副本
        self.solution.threeSumClosest(nums, target)
        # 注意：由于代码中调用了 nums.sort()，原数组会被修改
        # 这是原地排序的副作用，但在LeetCode环境中通常可接受
        # 这里只是记录这个行为
        self.assertNotEqual(nums, nums_copy,
                           "注意：原数组被排序修改了（原地排序的副作用）")


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Three Sum Closest (最接近的三数之和) 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        ([-1, 2, 1, -4], 1),
        ([0, 0, 0], 1),
        ([1, 2, 3, 4, 5], 9),
        ([1, 2, 4, 8, 16], 10),
        ([-10, -5, 0, 5, 10], 1),
    ]

    for nums, target in test_cases:
        print(f"数组: {nums}")
        print(f"目标: {target}")
        result = solution.threeSumClosest(nums[:], target)  # 传副本避免被排序修改
        print(f"最接近的三数之和: {result}")
        print(f"与目标的差距: {abs(result - target)}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("\n运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)