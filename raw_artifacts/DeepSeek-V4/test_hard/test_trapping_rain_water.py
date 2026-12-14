import unittest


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


class TestTrapRainWater(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        solution = Solution()
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        expected = 6
        self.assertEqual(solution.trap(height), expected)

    def test_example2(self):
        """测试示例2"""
        solution = Solution()
        height = [4, 2, 0, 3, 2, 5]
        expected = 9
        self.assertEqual(solution.trap(height), expected)

    def test_empty_array(self):
        """测试空数组"""
        solution = Solution()
        height = []
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_single_element(self):
        """测试单个元素"""
        solution = Solution()
        height = [5]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_two_elements(self):
        """测试两个元素"""
        solution = Solution()
        height = [1, 2]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_all_equal(self):
        """测试所有高度相等"""
        solution = Solution()
        height = [3, 3, 3, 3, 3]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_monotonic_increasing(self):
        """测试单调递增"""
        solution = Solution()
        height = [1, 2, 3, 4, 5]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_monotonic_decreasing(self):
        """测试单调递减"""
        solution = Solution()
        height = [5, 4, 3, 2, 1]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_valley(self):
        """测试山谷形状"""
        solution = Solution()
        height = [3, 0, 3]
        expected = 3
        self.assertEqual(solution.trap(height), expected)

    def test_deep_valley(self):
        """测试深谷"""
        solution = Solution()
        height = [5, 0, 5]
        expected = 5
        self.assertEqual(solution.trap(height), expected)

    def test_multiple_valleys(self):
        """测试多个山谷"""
        solution = Solution()
        height = [3, 0, 2, 0, 4]
        expected = 7  # 3 + 2 + 2 = 7
        self.assertEqual(solution.trap(height), expected)

    def test_complex_case(self):
        """测试复杂情况"""
        solution = Solution()
        height = [0, 2, 1, 0, 1, 3, 2, 1, 2, 0, 1]
        expected = 6
        self.assertEqual(solution.trap(height), expected)

    def test_plateau(self):
        """测试平台"""
        solution = Solution()
        height = [2, 0, 0, 2, 2, 0, 0, 2]
        expected = 8  # 2 + 2 + 2 + 2 = 8
        self.assertEqual(solution.trap(height), expected)

    def test_alternating_high_low(self):
        """测试高低交替"""
        solution = Solution()
        height = [5, 1, 5, 1, 5]
        expected = 8  # 4 + 4 = 8
        self.assertEqual(solution.trap(height), expected)

    def test_zero_heights(self):
        """测试全零高度"""
        solution = Solution()
        height = [0, 0, 0, 0]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_single_peak(self):
        """测试单峰"""
        solution = Solution()
        height = [1, 2, 3, 2, 1]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_two_peaks(self):
        """测试双峰"""
        solution = Solution()
        height = [1, 3, 2, 4, 1]
        expected = 1  # 在3和4之间，高度2可以存1单位水
        self.assertEqual(solution.trap(height), expected)

    def test_large_values(self):
        """测试大值"""
        solution = Solution()
        height = [100000, 0, 100000]
        expected = 100000
        self.assertEqual(solution.trap(height), expected)

    def test_staircase_pattern(self):
        """测试阶梯模式"""
        solution = Solution()
        height = [1, 2, 3, 4, 5, 4, 3, 2, 1]
        expected = 0
        self.assertEqual(solution.trap(height), expected)

    def test_wide_valley(self):
        """测试宽谷"""
        solution = Solution()
        height = [10, 0, 0, 0, 0, 10]
        expected = 40  # 10 * 4 = 40
        self.assertEqual(solution.trap(height), expected)

    def test_asymmetric_valley(self):
        """测试不对称山谷"""
        solution = Solution()
        height = [2, 0, 3, 0, 1]
        expected = 3  # 2 + 1 = 3
        self.assertEqual(solution.trap(height), expected)

    def test_complex_terrain(self):
        """测试复杂地形"""
        solution = Solution()
        height = [4, 1, 3, 1, 2, 1, 4]
        expected = 12
        self.assertEqual(solution.trap(height), expected)

    def test_alternating_pattern(self):
        """测试交替模式"""
        solution = Solution()
        height = [0, 1, 0, 1, 0, 1, 0]
        expected = 2
        self.assertEqual(solution.trap(height), expected)

    def test_long_array(self):
        """测试长数组"""
        solution = Solution()
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1] * 100
        # 每个周期6，100个周期就是600
        expected = 600
        self.assertEqual(solution.trap(height), expected)

    def test_maximum_height(self):
        """测试最大高度"""
        solution = Solution()
        height = [100000, 0, 100000, 0, 100000]
        expected = 200000
        self.assertEqual(solution.trap(height), expected)

    def test_random_case1(self):
        """测试随机情况1"""
        solution = Solution()
        height = [2, 0, 1, 3, 1, 2, 1, 4]
        expected = 8
        self.assertEqual(solution.trap(height), expected)

    def test_random_case2(self):
        """测试随机情况2"""
        solution = Solution()
        height = [3, 2, 1, 0, 1, 2, 3]
        expected = 9
        self.assertEqual(solution.trap(height), expected)

    def test_random_case3(self):
        """测试随机情况3"""
        solution = Solution()
        height = [1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        expected = 6
        self.assertEqual(solution.trap(height), expected)

    def test_peak_in_middle(self):
        """测试中间有峰"""
        solution = Solution()
        height = [2, 1, 0, 2, 0, 1, 2]
        expected = 5
        self.assertEqual(solution.trap(height), expected)

    def test_floor_at_zero(self):
        """测试底部为零"""
        solution = Solution()
        height = [0, 2, 0, 3, 0, 2, 0]
        expected = 7
        self.assertEqual(solution.trap(height), expected)

    def test_symmetric(self):
        """测试对称地形"""
        solution = Solution()
        height = [2, 0, 1, 0, 2]
        expected = 5
        self.assertEqual(solution.trap(height), expected)

    def test_unsorted_case(self):
        """测试未排序情况"""
        solution = Solution()
        height = [3, 1, 2, 0, 1, 3]
        expected = 6
        self.assertEqual(solution.trap(height), expected)


if __name__ == "__main__":
    unittest.main()
