class Solution(object):
    def combinationSum2(self, candidates, target):
        result = []
        candidates.sort()

        def recursive(candidates, target, currList, index):
            if target < 0:
                return

            if target == 0:
                result.append(currList)
                return

            previous = -1

            for start in range(index, len(candidates)):
                if previous != candidates[start]:
                    recursive(
                        candidates,
                        target - candidates[start],
                        currList + [candidates[start]],
                        start + 1
                    )
                    previous = candidates[start]

        recursive(candidates, target, [], 0)

        return result


# =====================================
# 测试代码
# =====================================

def normalize(result):
    """
    对结果排序，避免组合顺序影响测试
    例如:
    [[2,6],[1,7]]
    和
    [[1,7],[2,6]]
    认为相同
    """
    return sorted([sorted(item) for item in result])


def test_combination_sum2():

    solution = Solution()


    test_cases = [

        # Example 1
        {
            "candidates": [10,1,2,7,6,1,5],
            "target": 8,
            "expected": [
                [1,1,6],
                [1,2,5],
                [1,7],
                [2,6]
            ]
        },


        # Example 2
        {
            "candidates": [2,5,2,1,2],
            "target": 5,
            "expected": [
                [1,2,2],
                [5]
            ]
        },


        # 单个数字满足
        {
            "candidates": [1],
            "target": 1,
            "expected": [
                [1]
            ]
        },


        # 没有组合
        {
            "candidates": [2,3,5],
            "target": 1,
            "expected": []
        },


        # 全部数字相同
        {
            "candidates": [1,1,1,1],
            "target": 2,
            "expected": [
                [1,1]
            ]
        },


        # 多个重复数字，验证不能重复使用
        {
            "candidates": [1,1,2,2,2],
            "target": 4,
            "expected": [
                [1,1,2],
                [2,2]
            ]
        },


        # 只能使用一次数字
        {
            "candidates": [3,3,3],
            "target": 6,
            "expected": [
                [3,3]
            ]
        },


        # 复杂情况
        {
            "candidates": [1,1,1,2,2,3,4],
            "target": 6,
            "expected": [
                [1,1,4],
                [1,2,3],
                [2,4],
                [1,1,2,2]
            ]
        }
    ]


    for case in test_cases:

        candidates = case["candidates"]
        target = case["target"]
        expected = case["expected"]


        result = solution.combinationSum2(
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

        print("----------------------")


        assert result == expected, (
            f"Failed!\n"
            f"Input: {candidates}, target={target}\n"
            f"Expected: {expected}\n"
            f"Got: {result}"
        )


    print("All test cases passed!")


# =====================================
# 运行测试
# =====================================

if __name__ == "__main__":
    test_combination_sum2()