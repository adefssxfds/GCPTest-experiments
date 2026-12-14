from typing import List
import random


# ==============================
# 被测试代码
# ==============================

def max_area(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    max_water = 0

    while left < right:
        width = right - left
        current_height = min(height[left], height[right])
        current_area = width * current_height

        max_water = max(max_water, current_area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water



def max_area_brute_force(height: List[int]) -> int:
    max_water = 0
    n = len(height)

    for i in range(n):
        for j in range(i + 1, n):
            width = j - i
            current_height = min(height[i], height[j])
            area = width * current_height
            max_water = max(max_water, area)

    return max_water



def max_area_optimized(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    max_water = 0

    while left < right:

        left_height = height[left]
        right_height = height[right]

        width = right - left

        if left_height < right_height:
            area = left_height * width
            max_water = max(max_water, area)
            left += 1

        else:
            area = right_height * width
            max_water = max(max_water, area)
            right -= 1

    return max_water



# ==============================
# 测试函数
# ==============================

def test_max_area():

    test_cases = [

        # Example 1
        {
            "input": [1,8,6,2,5,4,8,3,7],
            "expected": 49
        },


        # Example 2
        {
            "input": [1,1],
            "expected": 1
        },


        # 两个柱子
        {
            "input": [5,10],
            "expected": 5
        },


        # 全部相同高度
        {
            "input": [5,5,5,5],
            "expected": 15
        },


        # 全0
        {
            "input": [0,0,0,0],
            "expected": 0
        },


        # 递增数组
        {
            "input": [1,2,3,4,5],
            "expected": 6
        },


        # 递减数组
        {
            "input": [5,4,3,2,1],
            "expected": 6
        },


        # 最大高度
        {
            "input": [10000,1,1,10000],
            "expected": 30000
        },


        # 中间最高
        {
            "input": [1,10,1],
            "expected": 2
        },


        # 复杂情况
        {
            "input": [2,3,4,5,18,17,6],
            "expected": 17
        }
    ]


    methods = [
        max_area,
        max_area_brute_force,
        max_area_optimized
    ]


    # 固定测试
    for case in test_cases:

        height = case["input"]
        expected = case["expected"]


        for method in methods:

            result = method(height)


            print(
                f"{method.__name__}: "
                f"Input={height}, "
                f"Output={result}, "
                f"Expected={expected}"
            )


            assert result == expected, (
                f"\nFailed!\n"
                f"Method: {method.__name__}\n"
                f"Input: {height}\n"
                f"Expected: {expected}\n"
                f"Got: {result}"
            )


        print("------------------------")



    # ==========================
    # 随机测试
    # 用暴力算法作为正确答案
    # ==========================

    for _ in range(100):

        n = random.randint(2, 50)

        height = [
            random.randint(0, 100)
            for _ in range(n)
        ]


        expected = max_area_brute_force(height)


        result1 = max_area(height)
        result2 = max_area_optimized(height)


        assert result1 == expected, (
            f"Random test failed max_area\n"
            f"height={height}\n"
            f"expected={expected}\n"
            f"got={result1}"
        )


        assert result2 == expected, (
            f"Random test failed max_area_optimized\n"
            f"height={height}\n"
            f"expected={expected}\n"
            f"got={result2}"
        )


    print("\nRandom tests passed!")

    print("\nAll test cases passed!")



# ==============================
# 执行测试
# ==============================

if __name__ == "__main__":
    test_max_area()