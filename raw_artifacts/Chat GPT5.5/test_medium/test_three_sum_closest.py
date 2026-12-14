class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()

        result, min_diff = 0, float('inf')
        n = len(nums)

        for i in range(n - 2):
            left = i + 1
            right = n - 1

            while left < right:
                curr_sum = nums[i] + nums[left] + nums[right]
                diff = abs(target - curr_sum)

                if diff < min_diff:
                    min_diff = diff
                    result = curr_sum

                if curr_sum < target:
                    left += 1
                elif curr_sum > target:
                    right -= 1
                else:
                    return curr_sum

        return result


# ==========================
# 测试代码
# ==========================

def test_threeSumClosest():

    solution = Solution()

    test_cases = [
        {
            "nums": [-1, 2, 1, -4],
            "target": 1,
            "expected": 2
        },

        {
            "nums": [0, 0, 0],
            "target": 1,
            "expected": 0
        },

        {
            "nums": [1, 1, 1, 0],
            "target": -100,
            "expected": 2
        },

        {
            "nums": [-3, -2, -5, 3, -4],
            "target": -1,
            "expected": -2
        },

        {
            "nums": [0, 1, 2],
            "target": 3,
            "expected": 3
        },

        {
            "nums": [1, 2, 5, 10, 11],
            "target": 12,
            "expected": 13
        },

        {
            "nums": [-1, 0, 1, 1, 55],
            "target": 3,
            "expected": 2
        },

        {
            "nums": [-1000, -500, 0, 500, 1000],
            "target": 100,
            "expected": 0
        },

        {
            "nums": [4, 0, 5, -5, 3, 3, 0, -4],
            "target": 1,
            "expected": 2
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):

        result = solution.threeSumClosest(
            case["nums"],
            case["target"]
        )

        if result == case["expected"]:
            print(f"Test {i + 1}: Passed ✅")
            passed += 1
        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Nums:", case["nums"])
            print("Target:", case["target"])
            print("Output:", result)
            print("Expected:", case["expected"])


    print("\n======================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("======================")


# 运行测试
test_threeSumClosest()