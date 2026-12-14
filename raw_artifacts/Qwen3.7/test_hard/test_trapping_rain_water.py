import unittest


# ================= 你的原始代码部分 =================
class Solution(object):
    def trap(self, height):
        if not height:
            return 0

        left, right = 0, len(height) - 1
        leftMax, rightMax = 0, 0
        result = 0
        while left < right:
            if height[left] < height[right]:
                if height[left] > leftMax:
                    leftMax = height[left]
                else:
                    result += leftMax - height[left]
                left += 1
            else:
                if height[right] > rightMax:
                    rightMax = height[right]
                else:
                    result += rightMax - height[right]
                right -= 1

        return result


# ================================================


# ================= 测试代码部分 =================
class TestTrapWater(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试题目中的示例 1"""
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        expected = 6
        self.assertEqual(self.solution.trap(height), expected)

    def test_example_2(self):
        """测试题目中的示例 2"""
        height = [4, 2, 0, 3, 2, 5]
        expected = 9
        self.assertEqual(self.solution.trap(height), expected)

    def test_empty_input(self):
        """测试空数组"""
        self.assertEqual(self.solution.trap([]), 0)

    def test_single_bar(self):
        """测试只有一个柱子，无法接水"""
        self.assertEqual(self.solution.trap([5]), 0)

    def test_two_bars(self):
        """测试只有两个柱子，无法接水"""
        self.assertEqual(self.solution.trap([3, 1]), 0)
        self.assertEqual(self.solution.trap([1, 3]), 0)

    def test_ascending_and_descending(self):
        """测试严格递增和严格递减的数组"""
        self.assertEqual(self.solution.trap([1, 2, 3, 4, 5]), 0)  # 严格递增
        self.assertEqual(self.solution.trap([5, 4, 3, 2, 1]), 0)  # 严格递减

    def test_flat_surface(self):
        """测试所有柱子高度相同"""
        self.assertEqual(self.solution.trap([3, 3, 3, 3]), 0)

    def test_large_valley(self):
        """测试中间凹陷较大的情况"""
        # 两边高，中间低
        height = [5, 0, 0, 0, 5]
        expected = 15
        self.assertEqual(self.solution.trap(height), expected)

    def test_multiple_valleys(self):
        """测试多个连续的凹陷"""
        height = [3, 0, 2, 0, 4]
        # 3和4之间：位置1存3，位置2存1，位置3存3 -> 3+1+3 = 7
        expected = 7
        self.assertEqual(self.solution.trap(height), expected)

    def test_leetcode_classic_case(self):
        """测试另一个经典的LeetCode测试用例"""
        height = [4, 2, 0, 3, 2, 5]
        expected = 9
        self.assertEqual(self.solution.trap(height), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
