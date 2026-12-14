import heapq
import unittest


# ================= 你的原始代码部分 =================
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


# ================================================


# ================= 测试代码部分 =================
class TestSkyline(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example_1(self):
        """测试题目中的示例 1"""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        self.assertEqual(self.solution.getSkyline(buildings), expected)

    def test_example_2(self):
        """测试题目中的示例 2 (相邻建筑)"""
        buildings = [[0, 2, 3], [2, 5, 3]]
        expected = [[0, 3], [5, 0]]
        self.assertEqual(self.solution.getSkyline(buildings), expected)

    def test_empty_buildings(self):
        """测试空输入"""
        buildings = []
        expected = []
        self.assertEqual(self.solution.getSkyline(buildings), expected)

    def test_single_building(self):
        """测试单个建筑"""
        buildings = [[1, 5, 10]]
        expected = [[1, 10], [5, 0]]
        self.assertEqual(self.solution.getSkyline(buildings), expected)

    def test_overlapping_same_height(self):
        """测试完全重叠且高度相同的建筑 (不应产生多余的中间点)"""
        buildings = [[1, 5, 10], [2, 6, 10]]
        expected = [[1, 10], [6, 0]]
        self.assertEqual(self.solution.getSkyline(buildings), expected)

    def test_nested_buildings(self):
        """测试嵌套建筑"""
        buildings = [[1, 10, 5], [3, 8, 10]]
        expected = [[1, 5], [3, 10], [8, 5], [10, 0]]
        self.assertEqual(self.solution.getSkyline(buildings), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
