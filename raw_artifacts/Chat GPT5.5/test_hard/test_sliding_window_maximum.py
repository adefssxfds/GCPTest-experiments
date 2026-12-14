from typing import List
from collections import deque
import heapq



# ==========================
# 方法1：单调队列 O(n)
# ==========================

def max_sliding_window(nums: List[int], k: int) -> List[int]:

    if not nums or k == 0:
        return []


    if k == 1:
        return nums


    dq = deque()

    result = []


    for i in range(len(nums)):


        # 移除已经离开窗口的元素

        while dq and dq[0] <= i - k:

            dq.popleft()



        # 保持队列递减

        while dq and nums[dq[-1]] <= nums[i]:

            dq.pop()



        dq.append(i)



        # 窗口形成后记录最大值

        if i >= k - 1:

            result.append(
                nums[dq[0]]
            )


    return result





# ==========================
# 方法2：最大堆 O(nlogn)
# ==========================

def max_sliding_window_heap(
        nums: List[int],
        k: int
):

    if not nums or k == 0:
        return []


    heap = []

    result = []



    for i in range(len(nums)):


        # Python默认小根堆，取负模拟最大堆

        heapq.heappush(
            heap,
            (-nums[i], i)
        )



        # 移除过期元素

        while heap and heap[0][1] <= i-k:

            heapq.heappop(heap)



        if i >= k-1:

            result.append(
                -heap[0][0]
            )


    return result





# ==========================
# 方法3：暴力 O(nk)
# ==========================

def max_sliding_window_brute_force(
        nums: List[int],
        k: int
):

    if not nums or k == 0:
        return []


    result = []


    for i in range(len(nums)-k+1):

        result.append(
            max(nums[i:i+k])
        )


    return result





# ==========================
# 测试代码
# ==========================

def test_max_sliding_window():


    test_cases = [


        # Example 1

        {
            "nums": [
                1,3,-1,-3,5,3,6,7
            ],

            "k":3,

            "expected":[
                3,3,5,5,6,7
            ]
        },



        # Example 2

        {
            "nums":[1],

            "k":1,

            "expected":[1]
        },



        # 单个窗口

        {
            "nums":[4,2,1],

            "k":3,

            "expected":[4]
        },



        # k=1

        {
            "nums":[2,1,5,3],

            "k":1,

            "expected":[
                2,1,5,3
            ]
        },



        # 递减数组

        {
            "nums":[9,8,7,6,5],

            "k":2,

            "expected":[
                9,8,7,6
            ]
        },



        # 递增数组

        {
            "nums":[1,2,3,4,5],

            "k":3,

            "expected":[
                3,4,5
            ]
        },



        # 重复元素

        {
            "nums":[5,5,5,5],

            "k":2,

            "expected":[
                5,5,5
            ]
        },



        # 负数

        {
            "nums":[
                -1,-3,-5,-2
            ],

            "k":2,

            "expected":[
                -1,-3,-2
            ]
        },



        # k等于数组长度

        {
            "nums":[
                1,7,2,9,3
            ],

            "k":5,

            "expected":[
                9
            ]
        },


        # 空数组

        {
            "nums":[],

            "k":1,

            "expected":[]
        }

    ]



    methods = [

        max_sliding_window,

        max_sliding_window_heap,

        max_sliding_window_brute_force

    ]



    for case in test_cases:


        nums = case["nums"]

        k = case["k"]

        expected = case["expected"]



        print(
            "\nInput:",
            nums,
            "k=",
            k
        )



        for method in methods:


            result = method(
                nums,
                k
            )


            print(
                method.__name__,
                "=>",
                result
            )


            assert result == expected, (

                f"Test failed!\n"
                f"Method:{method.__name__}\n"
                f"Input:{nums}\n"
                f"k:{k}\n"
                f"Expected:{expected}\n"
                f"Got:{result}"
            )



    print(
        "\nAll test cases passed!"
    )





# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_max_sliding_window()