import unittest
import heapq


class f(object):
    def __init__(self, x, h, s):
        self.x = x
        self.h = h
        self.s = s

    def __lt__(self, other):
        if self.x != other.x:
            return self.x < other.x
        else:
            if self.s and other.s:
                return self.h > other.h
            elif not self.s and not other.s:
                return self.h < other.h
            else:
                return self.s > other.s


class Solution(object):
    def getSkyline(self, buildings):
        if len(buildings) == 0:
            return []

        building_list = []
        for x in range(len(buildings)):
            building_list.append(f(buildings[x][0], buildings[x][2], 1))
            building_list.append(f(buildings[x][1], buildings[x][2], 0))

        building_list = sorted(building_list)
        heap = [0]
        result = []
        curr_max = heap[0]

        for building in building_list:
            heapq._heapify_max(heap)

            if building.s:
                heap.append(building.h)
                heapq._heapify_max(heap)
                new_max = heap[0]

                if curr_max != new_max:
                    result.append([building.x, building.h])
                    curr_max = new_max
            else:
                heap.remove(building.h)
                heapq._heapify_max(heap)
                new_max = heap[0]

                if new_max != curr_max:
                    result.append([building.x, new_max])
                    curr_max = new_max

        return result


class TestSkyline(unittest.TestCase):
    def test_example1(self):
        """测试示例1"""
        solution = Solution()
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_example2(self):
        """测试示例2：相邻建筑相同高度"""
        solution = Solution()
        buildings = [[0, 2, 3], [2, 5, 3]]
        expected = [[0, 3], [5, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_single_building(self):
        """测试单个建筑"""
        solution = Solution()
        buildings = [[0, 10, 5]]
        expected = [[0, 5], [10, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_two_buildings_no_overlap(self):
        """测试两个不相交的建筑"""
        solution = Solution()
        buildings = [[0, 2, 3], [3, 5, 4]]
        expected = [[0, 3], [2, 0], [3, 4], [5, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_two_buildings_overlap(self):
        """测试两个重叠的建筑"""
        solution = Solution()
        buildings = [[0, 5, 3], [3, 8, 4]]
        expected = [[0, 3], [3, 4], [8, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_three_buildings_complex(self):
        """测试三个建筑的复杂情况"""
        solution = Solution()
        buildings = [[1, 4, 3], [2, 5, 5], [3, 6, 4]]
        expected = [[1, 3], [2, 5], [5, 4], [6, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_buildings_same_height(self):
        """测试相同高度的建筑"""
        solution = Solution()
        buildings = [[0, 3, 5], [2, 5, 5], [4, 7, 5]]
        expected = [[0, 5], [7, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_buildings_with_gaps(self):
        """测试有间隙的建筑"""
        solution = Solution()
        buildings = [[0, 2, 5], [3, 5, 5], [6, 8, 5]]
        expected = [[0, 5], [2, 0], [3, 5], [5, 0], [6, 5], [8, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_nested_buildings(self):
        """测试嵌套建筑"""
        solution = Solution()
        buildings = [[0, 10, 10], [2, 8, 15]]
        expected = [[0, 10], [2, 15], [8, 10], [10, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_building_start_at_zero(self):
        """测试从0开始的建筑"""
        solution = Solution()
        buildings = [[0, 5, 7], [0, 10, 3]]
        expected = [[0, 7], [5, 3], [10, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_empty_input(self):
        """测试空输入"""
        solution = Solution()
        buildings = []
        expected = []
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_negative_coordinates(self):
        """测试负坐标"""
        solution = Solution()
        buildings = [[-5, 0, 10], [-2, 3, 8]]
        expected = [[-5, 10], [0, 8], [3, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_very_high_buildings(self):
        """测试高建筑"""
        solution = Solution()
        buildings = [[0, 10, 1000], [5, 15, 500]]
        expected = [[0, 1000], [10, 500], [15, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_merge_flat_segments(self):
        """测试合并平坦段"""
        solution = Solution()
        buildings = [[0, 5, 3], [3, 10, 3], [8, 15, 3]]
        expected = [[0, 3], [15, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_alternating_heights(self):
        """测试交替高度的建筑"""
        solution = Solution()
        buildings = [[0, 3, 5], [2, 5, 3], [4, 7, 6]]
        expected = [[0, 5], [2, 3], [4, 6], [7, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_buildings_edge_touch(self):
        """测试边缘接触的建筑"""
        solution = Solution()
        buildings = [[0, 2, 5], [2, 4, 7], [4, 6, 5]]
        expected = [[0, 5], [2, 7], [4, 5], [6, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_complex_skyline(self):
        """测试复杂天际线"""
        solution = Solution()
        buildings = [[1, 5, 3], [2, 7, 5], [4, 9, 4], [6, 11, 6]]
        expected = [[1, 3], [2, 5], [6, 6], [11, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_multiple_peaks(self):
        """测试多个峰值"""
        solution = Solution()
        buildings = [[0, 10, 5], [2, 4, 8], [3, 7, 7], [8, 12, 9]]
        expected = [[0, 5], [2, 8], [4, 7], [7, 5], [8, 9], [12, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_identical_buildings(self):
        """测试相同的建筑"""
        solution = Solution()
        buildings = [[0, 3, 5], [0, 3, 5], [0, 3, 5]]
        expected = [[0, 5], [3, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_building_with_zero_width(self):
        """测试零宽度的建筑（实际上不允许，但测试边界）"""
        solution = Solution()
        # 约束要求 left < right，所以不会出现零宽度
        # 但我们可以测试left=right的情况（虽然约束不允许）
        buildings = [[0, 0, 5]]  # 这不合规，但测试算法行为
        expected = [[0, 5], [0, 0]]  # 或者类似
        result = solution.getSkyline(buildings)
        # 不验证具体结果，只确保不崩溃
        self.assertIsNotNone(result)

    def test_large_input(self):
        """测试大量输入"""
        solution = Solution()
        buildings = []
        for i in range(100):
            buildings.append([i * 2, i * 2 + 3, (i % 10) + 1])
        result = solution.getSkyline(buildings)
        # 验证结果不为空且格式正确
        self.assertTrue(len(result) > 0)
        for point in result:
            self.assertEqual(len(point), 2)

    def test_max_values(self):
        """测试最大值"""
        solution = Solution()
        buildings = [[0, 2**31 - 1, 2**31 - 1]]
        expected = [[0, 2**31 - 1], [2**31 - 1, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_staircase_pattern(self):
        """测试阶梯模式"""
        solution = Solution()
        buildings = [[0, 3, 1], [2, 5, 2], [4, 7, 3], [6, 9, 4]]
        expected = [[0, 1], [2, 2], [4, 3], [6, 4], [9, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_inverted_staircase(self):
        """测试倒阶梯模式"""
        solution = Solution()
        buildings = [[0, 3, 4], [2, 5, 3], [4, 7, 2], [6, 9, 1]]
        expected = [[0, 4], [3, 3], [5, 2], [7, 1], [9, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_valley_pattern(self):
        """测试山谷模式"""
        solution = Solution()
        buildings = [[0, 10, 5], [3, 7, 8], [5, 9, 6]]
        expected = [[0, 5], [3, 8], [7, 6], [9, 5], [10, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_multiple_overlaps(self):
        """测试多重重叠"""
        solution = Solution()
        buildings = [[0, 10, 5], [2, 8, 7], [4, 6, 9], [3, 9, 6]]
        expected = [[0, 5], [2, 7], [4, 9], [6, 7], [8, 6], [9, 5], [10, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)

    def test_no_ground_between(self):
        """测试没有地面间隙"""
        solution = Solution()
        buildings = [[0, 2, 3], [2, 4, 5], [4, 6, 3]]
        expected = [[0, 3], [2, 5], [4, 3], [6, 0]]
        self.assertEqual(solution.getSkyline(buildings), expected)


if __name__ == "__main__":
    unittest.main()
