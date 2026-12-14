from itertools import combinations
import random


# ==========================
# Solution代码
# ==========================

class Solution(object):

    def fourSum(self, nums, target):

        sumMapping = {}

        for index_i in range(len(nums)-1):

            for index_j in range(index_i+1, len(nums)):

                currSum = nums[index_i] + nums[index_j]

                if currSum in sumMapping:
                    sumMapping[currSum].append(
                        (index_i, index_j)
                    )
                else:
                    sumMapping[currSum] = [
                        (index_i, index_j)
                    ]


        result = set()


        for key, value in sumMapping.items():

            diff = target - key


            if diff in sumMapping:

                firstSet = value
                secondSet = sumMapping[diff]


                for (i, j) in firstSet:

                    for (k, l) in secondSet:


                        # 四个index必须不同
                        if len({i, j, k, l}) != 4:
                            continue


                        fourlist = [
                            nums[i],
                            nums[j],
                            nums[k],
                            nums[l]
                        ]


                        fourlist.sort()


                        result.add(
                            tuple(fourlist)
                        )


        return list(result)



# ==========================
# 标准答案生成
# ==========================

def brute_force_four_sum(nums, target):

    result = set()


    # 枚举所有4个不同下标
    for quad in combinations(nums, 4):

        if sum(quad) == target:

            result.add(
                tuple(sorted(quad))
            )


    return sorted(result)



# ==========================
# 结果格式统一
# ==========================

def normalize(result):

    return sorted(
        [
            tuple(sorted(item))
            for item in result
        ]
    )



# ==========================
# 测试代码
# ==========================

def test_fourSum():

    solution = Solution()


    # 官方 + 边界测试

    test_cases = [

        # Example 1
        (
            [1,0,-1,0,-2,2],
            0
        ),


        # Example 2
        (
            [2,2,2,2,2],
            8
        ),


        # 无解
        (
            [1,2,3,4],
            100
        ),


        # 最小长度
        (
            [1,1,1,1],
            4
        ),


        # 全0
        (
            [0,0,0,0,0],
            0
        ),


        # 负数
        (
            [-3,-2,-1,0,1,2,3],
            0
        ),


        # 重复数字
        (
            [2,2,2,3,3,3],
            10
        ),


        # 大整数
        (
            [
                1000000000,
                1000000000,
                -1000000000,
                -1000000000
            ],
            0
        ),


        # 复杂情况
        (
            [
                5,1,0,-1,0,-2,3,-3
            ],
            0
        )

    ]



    # 固定测试

    for nums, target in test_cases:


        expected = brute_force_four_sum(
            nums,
            target
        )


        result = normalize(
            solution.fourSum(
                nums,
                target
            )
        )


        print("======================")
        print("nums:", nums)
        print("target:", target)
        print("result:", result)
        print("expected:", expected)



        assert result == expected, (

            "\nTest Failed!\n"
            f"nums={nums}\n"
            f"target={target}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print("\nFixed test cases passed!")



    # ==========================
    # 随机测试
    # ==========================

    for _ in range(200):

        n = random.randint(4, 8)


        nums = [
            random.randint(-10,10)
            for _ in range(n)
        ]


        target = random.randint(-20,20)



        expected = brute_force_four_sum(
            nums,
            target
        )


        result = normalize(
            solution.fourSum(
                nums,
                target
            )
        )


        assert result == expected, (

            "\nRandom test failed!\n"
            f"nums={nums}\n"
            f"target={target}\n"
            f"expected={expected}\n"
            f"got={result}"

        )


    print("Random tests passed!")

    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":
    test_fourSum()