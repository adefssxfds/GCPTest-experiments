class Solution(object):
    def searchRange(self, nums, target):

        if not nums:
            return [-1, -1]


        # Find first position
        left, right = 0, len(nums) - 1
        first_pos = -1


        while left <= right:

            mid = (left + right) // 2


            if nums[mid] == target:
                first_pos = mid
                right = mid - 1

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1



        if first_pos == -1:
            return [-1, -1]



        # Find last position
        left, right = 0, len(nums) - 1
        last_pos = -1


        while left <= right:

            mid = (left + right) // 2


            if nums[mid] == target:
                last_pos = mid
                left = mid + 1

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1


        return [first_pos, last_pos]



# ===================================
# 测试代码
# ===================================

def test_search_range():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "nums": [5,7,7,8,8,10],
            "target": 8,
            "expected": [3,4]
        },


        # Example 2
        {
            "nums": [5,7,7,8,8,10],
            "target": 6,
            "expected": [-1,-1]
        },


        # Example 3
        {
            "nums": [],
            "target": 0,
            "expected": [-1,-1]
        },


        # 单元素存在
        {
            "nums": [1],
            "target": 1,
            "expected": [0,0]
        },


        # 单元素不存在
        {
            "nums": [1],
            "target": 2,
            "expected": [-1,-1]
        },


        # 全部相同
        {
            "nums": [2,2,2,2,2],
            "target": 2,
            "expected": [0,4]
        },


        # 查找第一个元素
        {
            "nums": [1,2,3,4,5],
            "target": 1,
            "expected": [0,0]
        },


        # 查找最后一个元素
        {
            "nums": [1,2,3,4,5],
            "target": 5,
            "expected": [4,4]
        },


        # 多个重复，中间位置
        {
            "nums": [1,2,2,2,3,4],
            "target": 2,
            "expected": [1,3]
        },


        # 目标比所有元素大
        {
            "nums": [1,3,5,7],
            "target": 10,
            "expected": [-1,-1]
        },


        # 目标比所有元素小
        {
            "nums": [1,3,5,7],
            "target": 0,
            "expected": [-1,-1]
        },


        # 负数测试
        {
            "nums": [-10,-5,-5,0,5],
            "target": -5,
            "expected": [1,2]
        },


        # 大数组重复
        {
            "nums": [1]*1000 + [2]*500 + [3]*1000,
            "target": 2,
            "expected": [1000,1499]
        }

    ]



    for case in test_cases:

        nums = case["nums"]
        target = case["target"]
        expected = case["expected"]


        result = solution.searchRange(
            nums,
            target
        )


        print(
            f"nums={nums[:20]}..."
            f", target={target}, "
            f"output={result}, "
            f"expected={expected}"
        )


        assert result == expected, (
            "\nTest failed!\n"
            f"nums={nums}\n"
            f"target={target}\n"
            f"expected={expected}\n"
            f"got={result}"
        )


    print("\nAll test cases passed!")



# ===================================
# 执行测试
# ===================================

if __name__ == "__main__":
    test_search_range()