import heapq
from typing import List


# ==========================
# 第一种实现
# ==========================

class MedianFinder:

    def __init__(self):

        self.max_heap = []
        self.min_heap = []


    def addNum(self, num: int) -> None:

        heapq.heappush(
            self.max_heap,
            -num
        )

        largest_small = -heapq.heappop(
            self.max_heap
        )

        heapq.heappush(
            self.min_heap,
            largest_small
        )


        if len(self.min_heap) > len(self.max_heap):

            smallest_large = heapq.heappop(
                self.min_heap
            )

            heapq.heappush(
                self.max_heap,
                -smallest_large
            )


    def findMedian(self) -> float:

        if len(self.max_heap) > len(self.min_heap):

            return float(
                -self.max_heap[0]
            )

        else:

            return (
                -self.max_heap[0]
                + self.min_heap[0]
            ) / 2.0



# ==========================
# 第二种实现
# ==========================

class MedianFinderAlternative:

    def __init__(self):

        self.small = []
        self.large = []


    def addNum(self, num: int):

        if (
            not self.small
            or num <= -self.small[0]
        ):

            heapq.heappush(
                self.small,
                -num
            )

        else:

            heapq.heappush(
                self.large,
                num
            )


        if len(self.small) > len(self.large) + 1:

            val = -heapq.heappop(
                self.small
            )

            heapq.heappush(
                self.large,
                val
            )


        elif len(self.large) > len(self.small):

            val = heapq.heappop(
                self.large
            )

            heapq.heappush(
                self.small,
                -val
            )


    def findMedian(self):

        if len(self.small) == len(self.large):

            return (
                -self.small[0]
                + self.large[0]
            ) / 2.0

        else:

            return float(
                -self.small[0]
            )



# ==========================
# 第三种实现
# ==========================

class MedianFinderSorted:

    def __init__(self):

        self.nums = []


    def addNum(self, num: int):

        left = 0
        right = len(self.nums)


        while left < right:

            mid = (
                left + right
            ) // 2


            if self.nums[mid] < num:

                left = mid + 1

            else:

                right = mid


        self.nums.insert(
            left,
            num
        )


    def findMedian(self):

        n = len(self.nums)

        if n % 2 == 1:

            return float(
                self.nums[n // 2]
            )

        else:

            return (
                self.nums[n // 2 - 1]
                +
                self.nums[n // 2]
            ) / 2.0



# ==========================
# 测试代码
# ==========================

def test_median_finder():


    implementations = [
        MedianFinder,
        MedianFinderAlternative,
        MedianFinderSorted
    ]


    test_cases = [

        # Example 1
        (
            [1, 2, 3],
            [1.0, 1.5, 2.0]
        ),


        # 单个元素
        (
            [5],
            [5.0]
        ),


        # 两个元素
        (
            [1, 2],
            [1.0, 1.5]
        ),


        # 重复元素
        (
            [2, 2, 2, 2],
            [2.0, 2.0, 2.0, 2.0]
        ),


        # 负数
        (
            [-5, -10, -1],
            [-5.0, -7.5, -5.0]
        ),


        # 无序插入
        (
            [10, 3, 8, 1, 5],
            [10.0, 6.5, 8.0, 5.5, 5.0]
        ),


        # 极端值
        (
            [-100000, 100000],
            [-100000.0, 0.0]
        )
    ]



    for nums, expected_medians in test_cases:


        print(
            "\nTesting:",
            nums
        )


        all_results = []


        for cls in implementations:

            finder = cls()

            results = []


            for num in nums:

                finder.addNum(num)

                results.append(
                    finder.findMedian()
                )


            all_results.append(results)


            print(
                cls.__name__,
                results
            )


            # 验证单个实现
            assert results == expected_medians, (
                f"{cls.__name__} failed\n"
                f"Expected:{expected_medians}\n"
                f"Got:{results}"
            )


        # 验证三个实现一致

        assert (
            all_results[0]
            ==
            all_results[1]
            ==
            all_results[2]
        )


    print(
        "\nAll MedianFinder tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_median_finder()