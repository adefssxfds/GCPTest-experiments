class Solution(object):
    def threeSum(self, nums):
        nums.sort()

        if (len(nums) >= 3) and (nums[0] == nums[len(nums) - 1]) and (nums[0] == 0):
            return [[0, 0, 0]]

        result = []

        for index in range(len(nums) - 1):
            left = index + 1
            right = len(nums) - 1

            while left < right:
                currSum = nums[index] + nums[left] + nums[right]

                if currSum == 0:
                    result.append([nums[index], nums[left], nums[right]])
                    left += 1
                    right -= 1

                elif currSum < 0:
                    left += 1

                else:
                    right -= 1

        return [list(t) for t in set(tuple(element) for element in result)]


# ===========================
# 测试辅助函数
# ===========================

def normalize(result):
    """
    统一排序，解决输出顺序不确定的问题
    """
    return sorted([sorted(x) for x in result])


# ===========================
# 测试代码
# ===========================

def test_threeSum():

    solution = Solution()

    test_cases = [
        {
            "nums": [-1, 0, 1, 2, -1, -4],
            "expected": [
                [-1, -1, 2],
                [-1, 0, 1]
            ]
        },

        {
            "nums": [0, 1, 1],
            "expected": []
        },

        {
            "nums": [0, 0, 0],
            "expected": [
                [0, 0, 0]
            ]
        },

        {
            "nums": [-2, 0, 1, 1, 2],
            "expected": [
                [-2, 0, 2],
                [-2, 1, 1]
            ]
        },

        {
            "nums": [-4, -2, -2, 0, 2, 2, 4],
            "expected": [
                [-4, 0, 4],
                [-2, -2, 4],
                [-2, 0, 2]
            ]
        },

        {
            "nums": [1, 2, -2, -1],
            "expected": [
                [-2, 1, 1]
            ]
        },

        {
            "nums": [-1, -1, -1, 2, 2],
            "expected": [
                [-1, -1, 2]
            ]
        },

        {
            "nums": [3, -2, 1, 0],
            "expected": [
                [-2, -1, 3]
            ]
        },

        {
            "nums": [-5, 0, 5, 10, -10],
            "expected": [
                [-10, 0, 10],
                [-5, 0, 5]
            ]
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):

        result = solution.threeSum(case["nums"])

        if normalize(result) == normalize(case["expected"]):
            print(f"Test {i + 1}: Passed ✅")
            passed += 1

        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Input:", case["nums"])
            print("Output:", result)
            print("Expected:", case["expected"])


    print("\n======================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("======================")


# 运行测试
test_threeSum()