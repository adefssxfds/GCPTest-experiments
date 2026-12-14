import unittest


class Solution(object):
    def addBinary(self, a, b):
        result = ""

        carry = 0
        index_a, index_b = len(a)-1, len(b)-1
        while index_a >= 0 and index_b >= 0:
            result = str((int(a[index_a]) + int(b[index_b]) + carry) % 2) + result
            carry = (int(a[index_a]) + int(b[index_b]) + carry) // 2
            index_a -= 1
            index_b -= 1

        if index_a >= 0:
            while index_a >= 0:
                result = str((int(a[index_a]) + carry) % 2) + result
                carry = (int(a[index_a]) + carry) // 2
                index_a -= 1
        elif index_b >= 0:
            while index_b >= 0:
                result = str((int(b[index_b]) + carry) % 2) + result
                carry = (int(b[index_b]) + carry) // 2
                index_b -= 1

        if carry == 1:
            result = str(carry) + result
        return result


class TestAddBinary(unittest.TestCase):

    def setUp(self):
        self.solution = Solution()

    # 示例1
    def test_example1(self):
        self.assertEqual(self.solution.addBinary("11", "1"), "100")

    # 示例2
    def test_example2(self):
        self.assertEqual(self.solution.addBinary("1010", "1011"), "10101")

    # 两个0
    def test_zero(self):
        self.assertEqual(self.solution.addBinary("0", "0"), "0")

    # 一个0一个1
    def test_zero_one(self):
        self.assertEqual(self.solution.addBinary("0", "1"), "1")

    # 长度不同
    def test_different_length(self):
        self.assertEqual(self.solution.addBinary("1111", "1"), "10000")

    # 连续进位
    def test_all_carry(self):
        self.assertEqual(self.solution.addBinary("111", "111"), "1110")

    # 无进位
    def test_no_carry(self):
        self.assertEqual(self.solution.addBinary("1000", "0001"), "1001")

    # 只有一个字符串较长
    def test_longer_a(self):
        self.assertEqual(self.solution.addBinary("100000", "1"), "100001")

    def test_longer_b(self):
        self.assertEqual(self.solution.addBinary("1", "100000"), "100001")

    # 最终产生进位
    def test_final_carry(self):
        self.assertEqual(self.solution.addBinary("1", "1"), "10")


if __name__ == "__main__":
    unittest.main()