import unittest
import math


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
                for p in permute(nums[0:index] + nums[index + 1 :]):
                    result.append([nums[index]] + p)

            return result

        value = permute(nums)[k - 1]
        result = ""
        for val in value:
            result += str(val)
        return result


class TestGetPermutation(unittest.TestCase):
    def test_example1(self):
        """测试n=3, k=3，期望得到"213" """
        solution = Solution()
        n, k = 3, 3
        expected = "213"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_example2(self):
        """测试n=4, k=9，期望得到"2314" """
        solution = Solution()
        n, k = 4, 9
        expected = "2314"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_example3(self):
        """测试n=3, k=1，期望得到"123" """
        solution = Solution()
        n, k = 3, 1
        expected = "123"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_n_equals_1(self):
        """测试n=1, k=1，期望得到"1" """
        solution = Solution()
        n, k = 1, 1
        expected = "1"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_n_equals_2(self):
        """测试n=2的所有排列"""
        solution = Solution()
        test_cases = [(2, 1, "12"), (2, 2, "21")]
        for n, k, expected in test_cases:
            with self.subTest(n=n, k=k):
                self.assertEqual(solution.getPermutation(n, k), expected)

    def test_n_equals_3_all_permutations(self):
        """测试n=3的所有排列"""
        solution = Solution()
        expected_permutations = ["123", "132", "213", "231", "312", "321"]
        for k, expected in enumerate(expected_permutations, 1):
            with self.subTest(k=k):
                self.assertEqual(solution.getPermutation(3, k), expected)

    def test_n_equals_4_first_permutation(self):
        """测试n=4, k=1，期望得到"1234" """
        solution = Solution()
        n, k = 4, 1
        expected = "1234"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_n_equals_4_last_permutation(self):
        """测试n=4, k=24，期望得到"4321" """
        solution = Solution()
        n, k = 4, 24
        expected = "4321"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_n_equals_5_middle_permutation(self):
        """测试n=5, k=60"""
        solution = Solution()
        n, k = 5, 60
        # 手动验证或使用已知结果
        result = solution.getPermutation(n, k)
        self.assertEqual(len(result), n)
        self.assertEqual(set(result), set("12345"))

    def test_n_equals_6(self):
        """测试n=6, k=400"""
        solution = Solution()
        n, k = 6, 400
        result = solution.getPermutation(n, k)
        self.assertEqual(len(result), n)
        self.assertEqual(set(result), set("123456"))

    def test_n_equals_7(self):
        """测试n=7, k=1000"""
        solution = Solution()
        n, k = 7, 1000
        result = solution.getPermutation(n, k)
        self.assertEqual(len(result), n)
        self.assertEqual(set(result), set("1234567"))

    def test_n_equals_8(self):
        """测试n=8, k=5000"""
        solution = Solution()
        n, k = 8, 5000
        result = solution.getPermutation(n, k)
        self.assertEqual(len(result), n)
        self.assertEqual(set(result), set("12345678"))

    def test_n_equals_9(self):
        """测试n=9, k=100000"""
        solution = Solution()
        n, k = 9, 100000
        result = solution.getPermutation(n, k)
        self.assertEqual(len(result), n)
        self.assertEqual(set(result), set("123456789"))

    def test_largest_k(self):
        """测试最大的k值"""
        solution = Solution()
        n = 5
        k = math.factorial(n)
        expected = "54321"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_k_equals_factorial_minus_one(self):
        """测试k = n! - 1"""
        solution = Solution()
        n = 4
        k = math.factorial(n) - 1
        # 第23个排列是"4312"
        expected = "4312"
        self.assertEqual(solution.getPermutation(n, k), expected)

    def test_consecutive_permutations(self):
        """测试连续的几个排列是否正确"""
        solution = Solution()
        n = 4
        expected_sequence = [
            "1234",
            "1243",
            "1324",
            "1342",
            "1423",
            "1432",
            "2134",
            "2143",
            "2314",
            "2341",
            "2413",
            "2431",
            "3124",
            "3142",
            "3214",
            "3241",
            "3412",
            "3421",
            "4123",
            "4132",
            "4213",
            "4231",
            "4312",
            "4321",
        ]
        for k, expected in enumerate(expected_sequence, 1):
            with self.subTest(k=k):
                self.assertEqual(solution.getPermutation(n, k), expected)

    def test_lexicographic_order(self):
        """测试排列是否按字典序生成"""
        solution = Solution()
        n = 3
        permutations = []
        for k in range(1, math.factorial(n) + 1):
            permutations.append(solution.getPermutation(n, k))
        expected = ["123", "132", "213", "231", "312", "321"]
        self.assertEqual(permutations, expected)

    def test_string_contains_all_numbers(self):
        """测试结果字符串包含所有数字1-n"""
        solution = Solution()
        for n in range(1, 6):
            for k in range(1, math.factorial(n) + 1, max(1, math.factorial(n) // 10)):
                with self.subTest(n=n, k=k):
                    result = solution.getPermutation(n, k)
                    self.assertEqual(len(result), n)
                    self.assertEqual(set(result), set(str(i) for i in range(1, n + 1)))

    def test_performance_small_n(self):
        """测试小n的性能"""
        solution = Solution()
        for n in range(1, 7):
            for k in [1, math.factorial(n) // 2, math.factorial(n)]:
                with self.subTest(n=n, k=k):
                    result = solution.getPermutation(n, k)
                    self.assertEqual(len(result), n)

    def test_edge_case_k_equals_zero_should_raise(self):
        """测试k=0（虽然约束k>=1，但测试边界）"""
        solution = Solution()
        n = 3
        k = 0
        # 应该抛出IndexError
        with self.assertRaises(IndexError):
            solution.getPermutation(n, k)

    def test_edge_case_k_greater_than_factorial(self):
        """测试k大于n!（虽然约束k<=n!，但测试边界）"""
        solution = Solution()
        n = 3
        k = 7
        with self.assertRaises(IndexError):
            solution.getPermutation(n, k)

    def test_n_10_first_permutation(self):
        """测试n=10的第一个排列"""
        solution = Solution()
        n, k = 10, 1
        expected = "12345678910"
        result = solution.getPermutation(n, k)
        # 注意：这里字符串是"12345678910"，但n=10时数字是10，不是字符'10'
        # 由于实现是str(val)，所以"10"会变成"10"，长度为2
        self.assertEqual(result, expected)

    def test_n_10_last_permutation(self):
        """测试n=10的最后一个排列"""
        solution = Solution()
        n = 10
        k = math.factorial(n)
        result = solution.getPermutation(n, k)
        expected = "10987654321"
        self.assertEqual(result, expected)

    def test_permutation_uniqueness(self):
        """测试生成的排列是否唯一"""
        solution = Solution()
        n = 4
        permutations = set()
        for k in range(1, math.factorial(n) + 1):
            permutations.add(solution.getPermutation(n, k))
        self.assertEqual(len(permutations), math.factorial(n))


if __name__ == "__main__":
    unittest.main()
