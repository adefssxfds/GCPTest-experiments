class Solution(object):
    def getPermutation(self, n, k):

        nums = []

        for index in range(1, n + 1):
            nums.append(index)

        def permute(nums):
            if len(nums) == 0:
                return []

            if len(nums) == 1:
                return [nums]

            result = []

            for index in range(len(nums)):
                for p in permute(nums[0:index] + nums[index+1:]):
                    result.append([nums[index]] + p)

            return result

        value = permute(nums)[k-1]

        result = ""

        for val in value:
            result += str(val)

        return result



# ==========================
# 测试代码
# ==========================

def test_getPermutation():

    solution = Solution()

    test_cases = [

        # LeetCode Example
        {
            "n": 3,
            "k": 3,
            "expected": "213"
        },

        {
            "n": 3,
            "k": 1,
            "expected": "123"
        },

        {
            "n": 3,
            "k": 6,
            "expected": "321"
        },


        # n = 1
        {
            "n": 1,
            "k": 1,
            "expected": "1"
        },


        # n = 2
        {
            "n": 2,
            "k": 1,
            "expected": "12"
        },

        {
            "n": 2,
            "k": 2,
            "expected": "21"
        },


        # n = 4
        {
            "n": 4,
            "k": 9,
            "expected": "2314"
        },

        {
            "n": 4,
            "k": 24,
            "expected": "4321"
        },


        # n = 5
        {
            "n": 5,
            "k": 1,
            "expected": "12345"
        },

        {
            "n": 5,
            "k": 120,
            "expected": "54321"
        }

    ]


    for case in test_cases:

        n = case["n"]
        k = case["k"]
        expected = case["expected"]

        result = solution.getPermutation(n, k)

        print(
            f"n={n}, k={k}, "
            f"Output={result}, "
            f"Expected={expected}"
        )


        assert result == expected, (
            f"Test failed: "
            f"n={n}, k={k}, "
            f"expected {expected}, "
            f"got {result}"
        )


    print("\nAll test cases passed!")



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":
    test_getPermutation()