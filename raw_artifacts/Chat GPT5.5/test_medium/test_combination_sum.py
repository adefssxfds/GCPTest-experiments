class Solution(object):
    def combinationSum(self, candidates, target):

        result = []

        def recursive(candidates, target, currList, index):
            if target < 0:
                return

            if target == 0:
                result.append(currList)
                return

            for start in range(index, len(candidates)):
                recursive(
                    candidates,
                    target - candidates[start],
                    currList + [candidates[start]],
                    start
                )

        recursive(candidates, target, [], 0)

        return result



# ======================================
# 测试辅助函数
# ======================================

def normalize(result):
    """
    将结果排序，避免组合顺序影响测试

    例如:
    [[7], [2,2,3]]
    和
    [[2,2,3], [7]]

    视为相同
    """

    return sorted(
        [sorted(item) for item in result]
    )



# ======================================
# 测试函数
# ======================================

def test_combination_sum():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "candidates": [2,3,6,7],
            "target": 7,
            "expected": [
                [2,2,3],
                [7]
            ]
        },


        # Example 2
        {
            "candidates": [2,3,5],
            "target": 8,
            "expected": [
                [2,2,2,2],
                [2,3,3],
                [3,5]
            ]
        },


        # Example 3
        {
            "candidates": [2],
            "target": 1,
            "expected": []
        },


        # 单个数字无限使用
        {
            "candidates": [3],
            "target": 9,
            "expected": [
                [3,3,3]
            ]
        },


        # 没有任何组合
        {
            "candidates": [4,5,6],
            "target": 3,
            "expected": []
        },


        # 多种组合
        {
            "candidates": [2,3,5],
            "target": 10,
            "expected": [
                [2,2,2,2,2],
                [2,2,3,3],
                [2,3,5],
                [5,5]
            ]
        },


        # 验证不能改变数字使用顺序产生重复
        {
            "candidates": [2,4,6],
            "target": 8,
            "expected": [
                [2,2,2,2],
                [2,2,4],
                [2,6],
                [4,4]
            ]
        },


        # 较大target测试
        {
            "candidates": [5,10],
            "target": 20,
            "expected": [
                [5,5,5,5],
                [5,5,10],
                [10,10]
            ]
        },


        # 最小边界
        {
            "candidates": [2],
            "target": 2,
            "expected": [
                [2]
            ]
        }
    ]



    for case in test_cases:

        candidates = case["candidates"]
        target = case["target"]
        expected = case["expected"]


        result = solution.combinationSum(
            candidates,
            target
        )


        result = normalize(result)
        expected = normalize(expected)


        print(
            "Input:",
            candidates,
            "target =",
            target
        )

        print(
            "Output:",
            result
        )

        print(
            "Expected:",
            expected
        )

        print("------------------------")


        assert result == expected, (
            "\nTest Failed!\n"
            f"Input: {candidates}, target={target}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


    print("All test cases passed!")



# ======================================
# 运行测试
# ======================================

if __name__ == "__main__":
    test_combination_sum()