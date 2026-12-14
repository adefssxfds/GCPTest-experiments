from typing import List


# ==========================
# 方法1：Kadane算法
# ==========================

def max_sub_array(nums: List[int]) -> int:

    if not nums:
        return 0


    curr_sum = nums[0]

    result = nums[0]


    for index in range(1, len(nums)):

        curr_sum = max(
            nums[index],
            curr_sum + nums[index]
        )

        result = max(
            result,
            curr_sum
        )


    return result



# ==========================
# 方法2：分治法
# ==========================

def max_sub_array_divide_conquer(nums: List[int]) -> int:


    def max_crossing_sum(nums, left, mid, right):

        left_sum = float('-inf')

        sum_val = 0


        for i in range(mid, left-1, -1):

            sum_val += nums[i]

            left_sum = max(
                left_sum,
                sum_val
            )


        right_sum = float('-inf')

        sum_val = 0


        for i in range(mid+1, right+1):

            sum_val += nums[i]

            right_sum = max(
                right_sum,
                sum_val
            )


        return left_sum + right_sum



    def max_subarray_rec(nums, left, right):

        if left == right:

            return nums[left]


        mid = (left + right)//2


        left_max = max_subarray_rec(
            nums,
            left,
            mid
        )


        right_max = max_subarray_rec(
            nums,
            mid+1,
            right
        )


        cross_max = max_crossing_sum(
            nums,
            left,
            mid,
            right
        )


        return max(
            left_max,
            right_max,
            cross_max
        )


    if not nums:

        return 0


    return max_subarray_rec(
        nums,
        0,
        len(nums)-1
    )



# ==========================
# 方法3：返回索引
# ==========================

def max_sub_array_with_indices(nums: List[int]):


    if not nums:

        return 0, -1, -1



    max_sum = nums[0]

    curr_sum = nums[0]


    start = 0

    end = 0

    temp_start = 0



    for i in range(1, len(nums)):


        if curr_sum < 0:

            curr_sum = nums[i]

            temp_start = i

        else:

            curr_sum += nums[i]



        if curr_sum > max_sum:

            max_sum = curr_sum

            start = temp_start

            end = i



    return max_sum, start, end



# ==========================
# 测试函数
# ==========================

def run_test(nums, expected):


    print("="*60)

    print("Input:")

    print(nums)


    result1 = max_sub_array(nums)

    result2 = max_sub_array_divide_conquer(nums)

    result3, start, end = max_sub_array_with_indices(nums)



    print("\nExpected:", expected)


    print(
        "Kadane:",
        result1
    )


    print(
        "Divide Conquer:",
        result2
    )


    print(
        "With Indices:",
        result3,
        "range:",
        (start, end)
    )



    if result1 == expected:

        print("✅ Kadane Passed")

    else:

        print("❌ Kadane Failed")



    if result2 == expected:

        print("✅ Divide Conquer Passed")

    else:

        print("❌ Divide Conquer Failed")



    if result3 == expected:

        print("✅ Index Version Passed")

    else:

        print("❌ Index Version Failed")


    if start != -1:

        subarray = nums[start:end+1]

        print(
            "Subarray:",
            subarray
        )

        print(
            "Subarray Sum:",
            sum(subarray)
        )



# ==========================
# 测试案例
# ==========================

tests = [


    # Example 1

    (
        [-2,1,-3,4,-1,2,1,-5,4],
        6
    ),



    # Example 2

    (
        [1],
        1
    ),



    # Example 3

    (
        [5,4,-1,7,8],
        23
    ),



    # 全负数

    (
        [-5,-2,-8,-1],
        -1
    ),



    # 全正数

    (
        [1,2,3,4,5],
        15
    ),



    # 最大值在开头

    (
        [10,-2,-3,-4],
        10
    ),



    # 最大值在结尾

    (
        [-3,-2,5,6],
        11
    ),



    # 中间复杂情况

    (
        [-1,3,-2,5,-10,8],
        6
    ),



    # 两个元素

    (
        [-1,2],
        2
    ),



    (
        [-1,-2],
        -1
    ),



    # 交替

    (
        [2,-1,2,-1,2],
        4
    ),



    # 大规模

    (
        list(range(-100,101)),
        5050
    )

]



# ==========================
# 执行测试
# ==========================

for nums, answer in tests:

    run_test(
        nums,
        answer
    )