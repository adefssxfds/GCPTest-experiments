class Solution(object):
    def search(self, nums, target):
        if not nums:
            return -1

        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # 左半部分有序
            if nums[left] <= nums[mid]:

                # target 在左半部分
                if nums[left] <= target <= nums[mid]:
                    right = mid - 1

                # target 在右半部分
                else:
                    left = mid + 1

            # 右半部分有序
            else:

                # target 在右半部分
                if nums[mid] <= target <= nums[right]:
                    left = mid + 1

                # target 在左半部分
                else:
                    right = mid - 1

        return -1



# ======================
# 测试函数
# ======================

def test_search(nums, target, expected):
    solution = Solution()

    result = solution.search(nums, target)

    assert result == expected, (
        f"\n测试失败!"
        f"\nnums = {nums}"
        f"\ntarget = {target}"
        f"\n输出 = {result}"
        f"\n期望 = {expected}"
    )

    print(
        f"测试通过: nums={nums}, target={target}, result={result}"
    )


# ======================
# 测试案例
# ======================


# Case 1:
# 普通旋转数组，target在旋转点后
test_search(
    [4,5,6,7,0,1,2],
    0,
    4
)


# Case 2:
# target不存在
test_search(
    [4,5,6,7,0,1,2],
    3,
    -1
)


# Case 3:
# 单元素存在
test_search(
    [1],
    1,
    0
)


# Case 4:
# 单元素不存在
test_search(
    [1],
    0,
    -1
)


# Case 5:
# 没有旋转的升序数组
test_search(
    [1,2,3,4,5,6,7],
    5,
    4
)


# Case 6:
# 没有旋转，找第一个元素
test_search(
    [1,2,3,4,5],
    1,
    0
)


# Case 7:
# 没有旋转，找最后元素
test_search(
    [1,2,3,4,5],
    5,
    4
)


# Case 8:
# 旋转后target在左半部分
test_search(
    [6,7,8,1,2,3,4,5],
    7,
    1
)


# Case 9:
# 旋转后target在右半部分
test_search(
    [6,7,8,1,2,3,4,5],
    3,
    5
)


# Case 10:
# 旋转一个位置
test_search(
    [7,1,2,3,4,5,6],
    7,
    0
)


# Case 11:
# 大数组测试
test_search(
    [10,11,12,13,14,15,1,2,3,4,5,6,7,8,9],
    6,
    11
)


# Case 12:
# 负数测试
test_search(
    [-9,-8,-7,-6,-5,-10,-11],
    -10,
    5
)


print("\n====================")
print("所有测试通过！")
print("====================")