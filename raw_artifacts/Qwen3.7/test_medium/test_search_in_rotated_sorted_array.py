import unittest


class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        if not nums:
            return -1

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if target >= nums[left] and target <= nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if target >= nums[mid] and target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


class TestSearchInRotatedSortedArray(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()

    def assertSearch(self, nums, target, expected):
        """辅助方法：验证 search 结果"""
        result = self.solution.search(nums, target)
        self.assertEqual(result, expected,
                        f"nums={nums}, target={target}, Expected: {expected}, Got: {result}")

    def test_example_1(self):
        """测试示例1: 在旋转数组中找到目标值"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], 0, 4)

    def test_example_2(self):
        """测试示例2: 目标值不存在"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], 3, -1)

    def test_example_3(self):
        """测试示例3: 单元素数组，目标值不存在"""
        self.assertSearch([1], 0, -1)

    def test_single_element_found(self):
        """测试单元素数组，目标值存在"""
        self.assertSearch([5], 5, 0)

    def test_no_rotation(self):
        """测试未旋转的数组（k=0）"""
        self.assertSearch([1, 2, 3, 4, 5, 6, 7], 4, 3)

    def test_no_rotation_target_not_found(self):
        """测试未旋转的数组，目标值不存在"""
        self.assertSearch([1, 2, 3, 4, 5, 6, 7], 8, -1)

    def test_rotation_at_beginning(self):
        """测试旋转点在开头附近"""
        self.assertSearch([2, 3, 4, 5, 6, 7, 0, 1], 0, 6)

    def test_rotation_at_end(self):
        """测试旋转点在末尾附近"""
        self.assertSearch([6, 7, 0, 1, 2, 3, 4, 5], 7, 1)

    def test_target_at_rotation_point(self):
        """测试目标值正好在旋转点（最小值位置）"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], 0, 4)

    def test_target_at_first_element(self):
        """测试目标值在第一个位置"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], 4, 0)

    def test_target_at_last_element(self):
        """测试目标值在最后一个位置"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], 2, 6)

    def test_target_in_left_sorted_part(self):
        """测试目标值在左半段有序部分"""
        self.assertSearch([5, 6, 7, 8, 9, 1, 2, 3, 4], 7, 2)

    def test_target_in_right_sorted_part(self):
        """测试目标值在右半段有序部分"""
        self.assertSearch([5, 6, 7, 8, 9, 1, 2, 3, 4], 2, 6)

    def test_with_negative_values(self):
        """测试包含负数的数组"""
        self.assertSearch([-5, -3, -1, 0, 2, 4], -3, 1)

    def test_with_negative_values_rotated(self):
        """测试包含负数的旋转数组"""
        self.assertSearch([2, 4, -5, -3, -1, 0], -3, 3)

    def test_all_negative_values(self):
        """测试全负数数组"""
        self.assertSearch([-7, -6, -5, -4, -3, -2, -1], -5, 2)

    def test_all_negative_values_rotated(self):
        """测试全负数旋转数组"""
        self.assertSearch([-4, -3, -2, -1, -7, -6, -5], -7, 4)

    def test_large_numbers(self):
        """测试大数值"""
        self.assertSearch([9990, 9995, 10000, -10000, -9999], 10000, 2)

    def test_target_less_than_all(self):
        """测试目标值小于数组中所有元素"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], -1, -1)

    def test_target_greater_than_all(self):
        """测试目标值大于数组中所有元素"""
        self.assertSearch([4, 5, 6, 7, 0, 1, 2], 10, -1)

    def test_two_elements_found_first(self):
        """测试两元素数组，找到第一个"""
        self.assertSearch([2, 1], 2, 0)

    def test_two_elements_found_second(self):
        """测试两元素数组，找到第二个"""
        self.assertSearch([2, 1], 1, 1)

    def test_two_elements_not_found(self):
        """测试两元素数组，未找到"""
        self.assertSearch([2, 1], 3, -1)

    def test_three_elements_rotation(self):
        """测试三元素旋转数组"""
        self.assertSearch([3, 1, 2], 1, 1)

    def test_long_array(self):
        """测试较长数组"""
        nums = [11, 12, 13, 14, 15, 16, 17, 18, 19, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        self.assertSearch(nums, 5, 14)

    def test_long_array_not_found(self):
        """测试较长数组，目标值不存在"""
        nums = [11, 12, 13, 14, 15, 16, 17, 18, 19, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        self.assertSearch(nums, 20, -1)

    def test_max_size_array(self):
        """测试接近最大尺寸的数组"""
        # 创建一个长度为100的旋转数组
        original = list(range(100))
        rotated = original[37:] + original[:37]  # 旋转37位
        self.assertSearch(rotated, 50, (50 - 37) % 100)
        self.assertSearch(rotated, 20, (20 - 37) % 100)
        self.assertSearch(rotated, 999, -1)


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Search in Rotated Sorted Array 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([4, 5, 6, 7, 0, 1, 2], 3),
        ([1], 0),
        ([5], 5),
        ([1, 2, 3, 4, 5, 6, 7], 4),
        ([2, 3, 4, 5, 6, 7, 0, 1], 0),
        ([5, 6, 7, 8, 9, 1, 2, 3, 4], 2),
        ([2, 1], 1),
    ]

    for nums, target in test_cases:
        result = solution.search(nums, target)
        print(f"nums = {nums}")
        print(f"target = {target}")
        print(f"result = {result}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)