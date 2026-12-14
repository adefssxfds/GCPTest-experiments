import unittest
import copy


class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        zero, last = 0, len(nums) - 1
        index = 0
        while index <= last:
            if nums[index] == 1:
                index += 1
            elif nums[index] == 0:
                nums[index], nums[zero] = nums[zero], nums[index]
                index += 1
                zero += 1
            elif nums[index] == 2:
                nums[last], nums[index] = nums[index], nums[last]
                last -= 1


class SortColorsTestHelper:
    """测试辅助工具类"""

    @staticmethod
    def is_sorted_correctly(nums):
        """检查数组是否按 0, 1, 2 的顺序正确排序"""
        if not nums:
            return True
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                return False
        return True

    @staticmethod
    def count_colors(nums):
        """统计 0, 1, 2 的数量"""
        count = {0: 0, 1: 0, 2: 0}
        for num in nums:
            count[num] += 1
        return count


class TestSortColors(unittest.TestCase):

    def setUp(self):
        """在每个测试方法执行前创建 Solution 实例"""
        self.solution = Solution()
        self.helper = SortColorsTestHelper()

    def assertSortColors(self, input_nums, expected):
        """辅助方法：验证 sortColors 结果"""
        # 深拷贝输入用于对比
        input_copy = copy.deepcopy(input_nums)
        # 执行排序（原地修改）
        self.solution.sortColors(input_nums)
        # 验证结果
        self.assertEqual(input_nums, expected,
                        f"Input: {input_copy}\n"
                        f"Expected: {expected}\n"
                        f"Got: {input_nums}")
        # 额外验证：检查是否确实排好序了
        self.assertTrue(self.helper.is_sorted_correctly(input_nums),
                        f"Result {input_nums} is not sorted correctly!")
        # 额外验证：检查元素数量是否一致（没有丢失或新增元素）
        self.assertEqual(self.helper.count_colors(input_copy),
                        self.helper.count_colors(input_nums),
                        f"Element counts don't match! Input: {input_copy}, Output: {input_nums}")

    def test_example_1(self):
        """测试示例1"""
        nums = [2, 0, 2, 1, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.assertSortColors(nums, expected)

    def test_example_2(self):
        """测试示例2"""
        nums = [2, 0, 1]
        expected = [0, 1, 2]
        self.assertSortColors(nums, expected)

    def test_single_element_0(self):
        """测试单元素 [0]"""
        nums = [0]
        expected = [0]
        self.assertSortColors(nums, expected)

    def test_single_element_1(self):
        """测试单元素 [1]"""
        nums = [1]
        expected = [1]
        self.assertSortColors(nums, expected)

    def test_single_element_2(self):
        """测试单元素 [2]"""
        self.assertSortColors([2], [2])

    def test_two_elements_0_2(self):
        """测试两元素 [0, 2]"""
        self.assertSortColors([0, 2], [0, 2])

    def test_two_elements_2_0(self):
        """测试两元素 [2, 0]"""
        self.assertSortColors([2, 0], [0, 2])

    def test_two_elements_same(self):
        """测试两相同元素"""
        self.assertSortColors([2, 2], [2, 2])

    def test_all_zeros(self):
        """测试全0"""
        nums = [0, 0, 0, 0]
        expected = [0, 0, 0, 0]
        self.assertSortColors(nums, expected)

    def test_all_ones(self):
        """测试全1"""
        nums = [1, 1, 1, 1]
        expected = [1, 1, 1, 1]
        self.assertSortColors(nums, expected)

    def test_all_twos(self):
        """测试全2"""
        nums = [2, 2, 2, 2]
        expected = [2, 2, 2, 2]
        self.assertSortColors(nums, expected)

    def test_already_sorted(self):
        """测试已经排好序的数组"""
        nums = [0, 0, 1, 1, 2, 2]
        expected = [0, 0, 1, 1, 2, 2]
        self.assertSortColors(nums, expected)

    def test_reverse_sorted(self):
        """测试完全逆序"""
        nums = [2, 2, 1, 1, 0, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.assertSortColors(nums, expected)

    def test_only_0_and_1(self):
        """测试只包含0和1"""
        nums = [1, 0, 1, 0, 1]
        expected = [0, 0, 1, 1, 1]
        self.assertSortColors(nums, expected)

    def test_only_1_and_2(self):
        """测试只包含1和2"""
        nums = [2, 1, 2, 1, 2]
        expected = [1, 1, 2, 2, 2]
        self.assertSortColors(nums, expected)

    def test_only_0_and_2(self):
        """测试只包含0和2"""
        nums = [2, 0, 2, 0, 2]
        expected = [0, 0, 2, 2, 2]
        self.assertSortColors(nums, expected)

    def test_alternating_0_2(self):
        """测试交替的0和2"""
        nums = [0, 2, 0, 2, 0, 2]
        expected = [0, 0, 0, 2, 2, 2]
        self.assertSortColors(nums, expected)

    def test_many_elements(self):
        """测试较多元素"""
        nums = [2, 0, 2, 1, 1, 0, 2, 1, 0, 1, 2, 0]
        expected = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2]
        self.assertSortColors(nums, expected)

    def test_max_size_all_2_then_0(self):
        """测试最大尺寸，前半部分2后半部分0"""
        nums = [2] * 150 + [0] * 150
        expected = [0] * 150 + [2] * 150
        self.assertSortColors(nums, expected)

    def test_max_size_mixed(self):
        """测试最大尺寸，混合排列"""
        nums = [2, 0, 1] * 100  # 300个元素
        expected = [0] * 100 + [1] * 100 + [2] * 100
        self.assertSortColors(nums, expected)

    def test_one_of_each(self):
        """测试每种颜色各一个"""
        nums = [2, 0, 1]
        expected = [0, 1, 2]
        self.assertSortColors(nums, expected)

    def test_one_of_each_different_order(self):
        """测试每种颜色各一个，不同顺序"""
        nums = [1, 2, 0]
        expected = [0, 1, 2]
        self.assertSortColors(nums, expected)

    def test_zeros_at_end(self):
        """测试0全在末尾"""
        nums = [1, 2, 2, 1, 0, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.assertSortColors(nums, expected)

    def test_twos_at_beginning(self):
        """测试2全在开头"""
        nums = [2, 2, 0, 1, 0, 1]
        expected = [0, 0, 1, 1, 2, 2]
        self.assertSortColors(nums, expected)


def run_manual_demo():
    """手动演示运行效果"""
    print("=" * 60)
    print("Sort Colors 测试演示")
    print("=" * 60)

    solution = Solution()

    test_cases = [
        [2, 0, 2, 1, 1, 0],
        [2, 0, 1],
        [0],
        [2, 2, 1, 1, 0, 0],
        [1, 0, 1, 0, 1],
        [2, 0, 1, 2, 1, 0, 1, 2, 0],
    ]

    for nums in test_cases:
        original = copy.deepcopy(nums)
        solution.sortColors(nums)
        print(f"原数组: {original}")
        print(f"排序后: {nums}")
        print("-" * 40)


if __name__ == "__main__":
    # 先运行演示
    run_manual_demo()

    # 再运行单元测试
    print("运行单元测试...")
    print("=" * 60)
    unittest.main(verbosity=2)