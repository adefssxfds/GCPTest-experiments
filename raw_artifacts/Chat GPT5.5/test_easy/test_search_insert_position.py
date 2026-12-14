from typing import List


# ==========================
# Solution
# ==========================

def search_insert(nums: List[int], target: int) -> int:

    left, right = 0, len(nums) - 1


    while left <= right:

        mid = (left + right) // 2


        if nums[mid] == target:

            return mid


        elif nums[mid] < target:

            left = mid + 1


        else:

            right = mid - 1


    return left



# ==========================
# 测试函数
# ==========================

def run_test(nums, target, expected):

    result = search_insert(
        nums,
        target
    )


    print("=" * 50)

    print("nums =", nums)

    print("target =", target)

    print("Expected:", expected)

    print("Output:", result)


    if result == expected:

        print("✅ Test Passed")

    else:

        print("❌ Test Failed")



# ==========================
# 测试案例
# ==========================

tests = [

    # Example 1
    (
        [1,3,5,6],
        5,
        2
    ),


    # Example 2
    (
        [1,3,5,6],
        2,
        1
    ),


    # Example 3
    (
        [1,3,5,6],
        7,
        4
    ),


    # 插入开头
    (
        [1,3,5,6],
        0,
        0
    ),


    # 查找第一个元素
    (
        [1,3,5,6],
        1,
        0
    ),


    # 查找最后一个元素
    (
        [1,3,5,6],
        6,
        3
    ),


    # 单元素找到
    (
        [5],
        5,
        0
    ),


    # 单元素插入前
    (
        [5],
        1,
        0
    ),


    # 单元素插入后
    (
        [5],
        10,
        1
    ),


    # 两个元素
    (
        [1,3],
        2,
        1
    ),


    # 负数数组
    (
        [-10,-5,0,5,10],
        -6,
        1
    ),


    # 负数查找
    (
        [-10,-5,0,5,10],
        -5,
        1
    ),


    # 大数组中间插入
    (
        list(range(0,100,2)),
        51,
        26
    ),


    # 最大值后插入
    (
        [2,4,6,8,10],
        20,
        5
    )

]


# ==========================
# 执行测试
# ==========================

for nums, target, expected in tests:

    run_test(
        nums,
        target,
        expected
    )