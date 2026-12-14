class Solution(object):
    def sortColors(self, nums):
        zero, last = 0, len(nums)-1
        index = 0

        while index <= last:
            if nums[index] == 1:
                index += 1

            elif nums[index] == 0:
                nums[index], nums[zero] = nums[zero], nums[index]
                index += 1
                zero += 1

            elif nums[index] == 2:
                nums[last], nums[index] = nums[index], nums[last]
                last -= 1



# ==========================
# 测试代码
# ==========================

def test_sort_colors(nums, expected):
    solution = Solution()

    # 保存原数组引用，验证原地修改
    original_id = id(nums)

    solution.sortColors(nums)

    # 验证结果
    assert nums == expected, (
        "\n测试失败!"
        f"\n输入: {expected}"
        f"\n输出: {nums}"
        f"\n期望: {expected}"
    )

    # 验证in-place
    assert id(nums) == original_id, \
        "没有进行原地修改"

    print("测试通过:", nums)



# ==========================
# 测试案例
# ==========================


# Case 1:
# 示例1
test_sort_colors(
    [2,0,2,1,1,0],
    [0,0,1,1,2,2]
)



# Case 2:
# 示例2
test_sort_colors(
    [2,0,1],
    [0,1,2]
)



# Case 3:
# 已经排序
test_sort_colors(
    [0,0,1,1,2,2],
    [0,0,1,1,2,2]
)



# Case 4:
# 完全逆序
test_sort_colors(
    [2,2,1,1,0,0],
    [0,0,1,1,2,2]
)



# Case 5:
# 全部为0
test_sort_colors(
    [0,0,0,0],
    [0,0,0,0]
)



# Case 6:
# 全部为1
test_sort_colors(
    [1,1,1,1],
    [1,1,1,1]
)



# Case 7:
# 全部为2
test_sort_colors(
    [2,2,2,2],
    [2,2,2,2]
)



# Case 8:
# 单元素
test_sort_colors(
    [1],
    [1]
)



# Case 9:
# 两个元素
test_sort_colors(
    [2,0],
    [0,2]
)



# Case 10:
# 大量交错
test_sort_colors(
    [2,1,0,2,1,0,2,1,0],
    [0,0,0,1,1,1,2,2,2]
)



# Case 11:
# 随机组合
test_sort_colors(
    [1,2,0,1,2,0,1,2,0,1],
    [0,0,0,1,1,1,1,2,2,2]
)



print("\n====================")
print("全部测试通过！")
print("====================")