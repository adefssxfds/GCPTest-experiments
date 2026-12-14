import heapq
from collections import defaultdict


# ==========================
# Solution
# ==========================

class Solution(object):

    def getSkyline(self, buildings):

        if not buildings:
            return []


        events = []


        # 创建事件
        for left, right, height in buildings:

            # 左边界，加入建筑
            events.append(
                (left, -height, right)
            )

            # 右边界
            events.append(
                (right, 0, 0)
            )


        # 按 x 排序
        # 高度负数保证高楼优先处理
        events.sort()


        result = []


        # 最大堆
        # (-height, right)
        heap = [
            (0, float("inf"))
        ]


        index = 0


        while index < len(events):

            x = events[index][0]


            # 处理同一个x坐标的所有事件

            while (
                index < len(events)
                and events[index][0] == x
            ):


                left, neg_h, right = events[index]


                if neg_h != 0:

                    # 添加建筑

                    heapq.heappush(
                        heap,
                        (
                            neg_h,
                            right
                        )
                    )


                index += 1



            # 删除已经结束的建筑

            while heap and heap[0][1] <= x:

                heapq.heappop(heap)



            current_height = -heap[0][0]



            # 高度变化产生关键点

            if (
                not result
                or result[-1][1] != current_height
            ):

                result.append(
                    [
                        x,
                        current_height
                    ]
                )



        return result




# ==========================
# 测试辅助函数
# ==========================

def normalize(result):

    return result



# ==========================
# 测试代码
# ==========================

def test_getSkyline():


    solution = Solution()



    test_cases = [


        # Example 1

        {
            "input": [
                [2,9,10],
                [3,7,15],
                [5,12,12],
                [15,20,10],
                [19,24,8]
            ],

            "expected": [
                [2,10],
                [3,15],
                [7,12],
                [12,0],
                [15,10],
                [20,8],
                [24,0]
            ]
        },



        # Example 2

        {
            "input": [
                [0,2,3],
                [2,5,3]
            ],

            "expected": [
                [0,3],
                [5,0]
            ]
        },



        # 单个建筑

        {
            "input": [
                [1,5,10]
            ],

            "expected": [
                [1,10],
                [5,0]
            ]
        },



        # 完全包含

        {
            "input": [
                [1,10,5],
                [2,6,10]
            ],

            "expected": [
                [1,5],
                [2,10],
                [6,5],
                [10,0]
            ]
        },



        # 高度相同相邻建筑

        {
            "input": [
                [0,2,3],
                [2,4,3]
            ],

            "expected": [
                [0,3],
                [4,0]
            ]
        },



        # 多个重叠建筑

        {
            "input": [
                [1,3,4],
                [2,5,5],
                [4,6,3]
            ],

            "expected": [
                [1,4],
                [2,5],
                [5,3],
                [6,0]
            ]
        },


        # 空输入

        {
            "input": [],

            "expected": []
        }

    ]



    for case in test_cases:


        buildings = case["input"]

        expected = case["expected"]


        result = solution.getSkyline(
            buildings
        )


        print(
            "\nInput:",
            buildings
        )


        print(
            "Output:",
            result
        )


        print(
            "Expected:",
            expected
        )


        assert result == expected, (

            f"Test failed!\n"
            f"Input:{buildings}\n"
            f"Expected:{expected}\n"
            f"Got:{result}"
        )



    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_getSkyline()