class Interval(object):

    def __init__(self, s=0, e=0):
        self.start = s
        self.end = e

    def __repr__(self):
        return f"[{self.start},{self.end}]"



class Solution(object):

    def insert(self, intervals, newInterval):

        result = []

        i = 0
        n = len(intervals)


        # 1. 添加所有在新区间左侧的区间
        while i < n and intervals[i].end < newInterval.start:

            result.append(intervals[i])
            i += 1


        # 2. 合并所有重叠区间
        while i < n and intervals[i].start <= newInterval.end:

            newInterval.start = min(
                newInterval.start,
                intervals[i].start
            )

            newInterval.end = max(
                newInterval.end,
                intervals[i].end
            )

            i += 1


        # 添加合并后的新区间
        result.append(newInterval)


        # 3. 添加右侧剩余区间
        while i < n:

            result.append(intervals[i])
            i += 1


        return result



# ==========================
# 测试代码
# ==========================

def test_insert_interval():


    solution = Solution()


    test_cases = [

        # Example 1
        (
            [[1,3],[6,9]],
            [2,5],
            [[1,5],[6,9]]
        ),


        # Example 2
        (
            [[1,2],[3,5],[6,7],[8,10],[12,16]],
            [4,8],
            [[1,2],[3,10],[12,16]]
        ),


        # 空数组
        (
            [],
            [5,7],
            [[5,7]]
        ),


        # 插入到最前面
        (
            [[3,5],[7,9]],
            [0,1],
            [[0,1],[3,5],[7,9]]
        ),


        # 插入到最后
        (
            [[1,2],[3,5]],
            [6,8],
            [[1,2],[3,5],[6,8]]
        ),


        # 完全覆盖所有区间
        (
            [[1,3],[6,9]],
            [0,10],
            [[0,10]]
        ),


        # 新区间包含已有区间
        (
            [[2,3],[5,7]],
            [1,8],
            [[1,8]]
        ),


        # 多个区间合并
        (
            [[1,2],[4,5],[7,8]],
            [2,7],
            [[1,8]]
        )
    ]



    for intervals, new_interval, expected in test_cases:


        # 转换为 Interval 对象
        interval_objects = [
            Interval(start, end)
            for start, end in intervals
        ]


        new_obj = Interval(
            new_interval[0],
            new_interval[1]
        )


        result = solution.insert(
            interval_objects,
            new_obj
        )


        # 转换为二维数组比较
        result_list = [
            [item.start, item.end]
            for item in result
        ]


        print(
            "Input:",
            intervals,
            "Insert:",
            new_interval
        )

        print(
            "Output:",
            result_list
        )

        print(
            "Expected:",
            expected
        )

        print("------------------------")


        assert result_list == expected, (

            f"Test failed!\n"
            f"Input: {intervals}\n"
            f"New: {new_interval}\n"
            f"Expected: {expected}\n"
            f"Got: {result_list}"

        )


    print(
        "All insert interval tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_insert_interval()