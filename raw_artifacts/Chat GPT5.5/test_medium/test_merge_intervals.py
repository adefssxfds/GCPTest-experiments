import random


# ======================================
# Solution
# ======================================

class Solution(object):

    def merge(self, intervals):

        if not intervals:
            return []


        # 按 start 排序
        intervals.sort(
            key=lambda x: x[0]
        )


        merged = []


        for interval in intervals:

            # 当前区间不重叠
            if not merged or merged[-1][1] < interval[0]:

                merged.append(interval)


            else:

                # 合并
                merged[-1][1] = max(
                    merged[-1][1],
                    interval[1]
                )


        return merged



# ======================================
# 暴力验证函数
# 用于随机测试
# ======================================

def brute_force(intervals):

    if not intervals:
        return []


    intervals = sorted(
        intervals,
        key=lambda x:x[0]
    )


    changed = True


    while changed:

        changed = False

        result = []


        current = intervals[0]


        for i in range(1,len(intervals)):

            nxt = intervals[i]


            if current[1] >= nxt[0]:

                current = [
                    current[0],
                    max(
                        current[1],
                        nxt[1]
                    )
                ]

                changed = True


            else:

                result.append(current)

                current = nxt


        result.append(current)


        intervals = result


    return intervals



# ======================================
# Example 测试
# ======================================

def test_examples():

    solution = Solution()


    cases = [

        (
            [[1,3],[2,6],[8,10],[15,18]],
            [[1,6],[8,10],[15,18]]
        ),


        (
            [[1,4],[4,5]],
            [[1,5]]
        ),


        (
            [[4,7],[1,4]],
            [[1,7]]
        )

    ]


    for intervals, expected in cases:


        result = solution.merge(
            intervals
        )


        assert result == expected, (

            f"Example failed\n"
            f"Input:{intervals}\n"
            f"Expected:{expected}\n"
            f"Got:{result}"

        )


    print("Example tests passed!")



# ======================================
# 边界测试
# ======================================

def test_edge_cases():

    solution = Solution()


    cases = [

        # 单区间
        (
            [[1,2]],
            [[1,2]]
        ),


        # 完全不重叠
        (
            [[1,2],[3,4],[5,6]],
            [[1,2],[3,4],[5,6]]
        ),


        # 全部覆盖
        (
            [[1,10],[2,3],[4,5]],
            [[1,10]]
        ),


        # 逆序输入
        (
            [[5,7],[1,3],[2,6]],
            [[1,7]]
        ),


        # 相同区间
        (
            [[1,5],[1,5]],
            [[1,5]]
        ),


        # 空数组
        (
            [],
            []
        )

    ]


    for intervals, expected in cases:


        result = solution.merge(
            intervals
        )


        assert result == expected, (

            f"Edge failed\n"
            f"input={intervals}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print("Edge tests passed!")



# ======================================
# 随机测试
# 与暴力算法比较
# ======================================

def random_test():

    solution = Solution()


    print(
        "Running random tests..."
    )


    for _ in range(1000):


        n = random.randint(
            1,
            30
        )


        intervals = []


        for _ in range(n):

            a = random.randint(
                0,
                50
            )

            b = random.randint(
                a,
                50
            )


            intervals.append(
                [a,b]
            )


        expected = brute_force(
            intervals.copy()
        )


        result = solution.merge(
            intervals.copy()
        )


        assert result == expected, (

            f"Random failed\n"
            f"input={intervals}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print(
        "Random tests passed!"
    )



# ======================================
# 最大规模测试
# intervals <= 10000
# ======================================

def performance_test():

    solution = Solution()


    print(
        "Running performance test..."
    )


    intervals = []


    for _ in range(10000):

        start = random.randint(
            0,
            10000
        )

        end = random.randint(
            start,
            10000
        )


        intervals.append(
            [start,end]
        )


    result = solution.merge(
        intervals
    )


    assert isinstance(
        result,
        list
    )


    print(
        "Performance test passed!"
    )



# ======================================
# Main
# ======================================

if __name__ == "__main__":


    test_examples()


    test_edge_cases()


    random_test()


    performance_test()


    print(
        "\n=========================="
    )

    print(
        "All tests passed successfully!"
    )

    print(
        "=========================="
    )