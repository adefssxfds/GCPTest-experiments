class TreeNode(object):
    def __init__(self, val):
        self.right = None
        self.left = None
        self.val = val
        self.count = 1


class Solution(object):

    def countSmaller(self, nums):
        if len(nums) == 0:
            return []

        node = TreeNode(nums[len(nums)-1])

        result = [0]

        for index in range(len(nums)-2, -1, -1):
            result.append(
                self.insertNode(
                    node,
                    nums[index]
                )
            )

        return result[::-1]


    def insertNode(self, node, val):

        totalCount = 0

        while True:

            if val <= node.val:

                node.count += 1

                if node.left is None:
                    node.left = TreeNode(val)
                    break
                else:
                    node = node.left

            else:

                totalCount += node.count

                if node.right is None:
                    node.right = TreeNode(val)
                    break

                else:
                    node = node.right

        return totalCount



# ==========================
# 测试代码
# ==========================

def test_count_smaller():

    solution = Solution()


    test_cases = [

        # Example 1
        (
            [5, 2, 6, 1],
            [2, 1, 1, 0]
        ),

        # Example 2
        (
            [-1],
            [0]
        ),

        # Example 3
        (
            [-1, -1],
            [0, 0]
        ),


        # 空数组
        (
            [],
            []
        ),


        # 递增数组
        (
            [1, 2, 3, 4, 5],
            [0, 0, 0, 0, 0]
        ),


        # 递减数组
        (
            [5, 4, 3, 2, 1],
            [4, 3, 2, 1, 0]
        ),


        # 全部重复
        (
            [2, 2, 2, 2],
            [0, 0, 0, 0]
        ),


        # 混合正负数
        (
            [3, -2, 5, -1, 0],
            [3, 0, 2, 0, 0]
        ),


        # 复杂情况
        (
            [7, 5, 8, 6, 4],
            [3, 2, 2, 1, 0]
        )
    ]


    for nums, expected in test_cases:

        result = solution.countSmaller(nums)


        print(
            f"Input: {nums}"
        )

        print(
            f"Output: {result}"
        )

        print(
            f"Expected: {expected}"
        )

        print("----------------")


        # 验证结果
        assert result == expected, (
            f"Test failed!\n"
            f"Input: {nums}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


        # 验证长度
        assert len(result) == len(nums)


    print(
        "All countSmaller tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":
    test_count_smaller()