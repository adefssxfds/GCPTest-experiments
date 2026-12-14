class Solution(object):
    def subsets(self, nums):
        result = [[]]

        for num in nums:
            for j in range(len(result)):
                result.append(result[j] + [num])

        return result


# ==========================
# 测试代码
# ==========================

def normalize(subsets):
    """
    将子集结果排序，方便比较
    因为题目允许任意顺序返回
    """
    return sorted([sorted(x) for x in subsets])


def test_subsets():
    solution = Solution()

    test_cases = [
        {
            "input": [1, 2, 3],
            "expected": [
                [],
                [1],
                [2],
                [3],
                [1, 2],
                [1, 3],
                [2, 3],
                [1, 2, 3]
            ]
        },

        {
            "input": [0],
            "expected": [
                [],
                [0]
            ]
        },

        {
            "input": [1, 2],
            "expected": [
                [],
                [1],
                [2],
                [1, 2]
            ]
        },

        {
            "input": [-1, 0, 1],
            "expected": [
                [],
                [-1],
                [0],
                [1],
                [-1, 0],
                [-1, 1],
                [0, 1],
                [-1, 0, 1]
            ]
        },

        {
            "input": [5],
            "expected": [
                [],
                [5]
            ]
        },

        {
            "input": [1, 2, 3, 4],
            "expected": [
                [],
                [1],
                [2],
                [3],
                [4],
                [1,2],
                [1,3],
                [1,4],
                [2,3],
                [2,4],
                [3,4],
                [1,2,3],
                [1,2,4],
                [1,3,4],
                [2,3,4],
                [1,2,3,4]
            ]
        }
    ]


    passed = 0

    for i, case in enumerate(test_cases):

        result = solution.subsets(case["input"])

        if normalize(result) == normalize(case["expected"]):
            print(f"Test {i + 1}: Passed ✅")
            passed += 1
        else:
            print(f"Test {i + 1}: Failed ❌")
            print("Input:", case["input"])
            print("Output:", result)
            print("Expected:", case["expected"])


    print("\n======================")
    print(f"Passed {passed}/{len(test_cases)} tests")
    print("======================")


# 执行测试
test_subsets()