import unittest
import random
from typing import List


def max_profit(prices: List[int]) -> int:
    if not prices or len(prices) < 2:
        return 0

    min_price = prices[0]
    max_profit_value = 0

    for price in prices[1:]:
        max_profit_value = max(max_profit_value, price - min_price)
        min_price = min(min_price, price)

    return max_profit_value


def max_profit_brute_force(prices: List[int]) -> int:
    if not prices or len(prices) < 2:
        return 0

    max_profit_value = 0

    for buy_day in range(len(prices) - 1):
        for sell_day in range(buy_day + 1, len(prices)):
            profit = prices[sell_day] - prices[buy_day]
            max_profit_value = max(max_profit_value, profit)

    return max_profit_value


def max_profit_kadane_style(prices: List[int]) -> int:
    if not prices or len(prices) < 2:
        return 0

    max_profit_value = 0
    current_profit = 0

    for i in range(1, len(prices)):
        daily_change = prices[i] - prices[i - 1]
        current_profit = max(0, current_profit + daily_change)
        max_profit_value = max(max_profit_value, current_profit)

    return max_profit_value


def max_profit_with_indices(prices: List[int]) -> tuple[int, int, int]:
    if not prices or len(prices) < 2:
        return (0, -1, -1)

    min_price = prices[0]
    min_price_index = 0
    max_profit_value = 0
    best_buy_day = -1
    best_sell_day = -1

    for i in range(1, len(prices)):
        current_profit = prices[i] - min_price

        if current_profit > max_profit_value:
            max_profit_value = current_profit
            best_buy_day = min_price_index
            best_sell_day = i

        if prices[i] < min_price:
            min_price = prices[i]
            min_price_index = i

    return (max_profit_value, best_buy_day, best_sell_day)


class TestBestTimeToBuyAndSellStock(unittest.TestCase):

    # ---------- Examples ----------
    def test_example1(self):
        prices = [7, 1, 5, 3, 6, 4]
        self.assertEqual(max_profit(prices), 5)
        self.assertEqual(max_profit_brute_force(prices), 5)
        self.assertEqual(max_profit_kadane_style(prices), 5)

    def test_example2(self):
        prices = [7, 6, 4, 3, 1]
        self.assertEqual(max_profit(prices), 0)
        self.assertEqual(max_profit_brute_force(prices), 0)
        self.assertEqual(max_profit_kadane_style(prices), 0)

    # ---------- Minimum / Boundary ----------
    def test_empty(self):
        prices = []
        self.assertEqual(max_profit(prices), 0)
        self.assertEqual(max_profit_brute_force(prices), 0)
        self.assertEqual(max_profit_kadane_style(prices), 0)

    def test_single_element(self):
        prices = [5]
        self.assertEqual(max_profit(prices), 0)
        self.assertEqual(max_profit_brute_force(prices), 0)
        self.assertEqual(max_profit_kadane_style(prices), 0)

    def test_two_days_profit(self):
        prices = [1, 5]
        self.assertEqual(max_profit(prices), 4)

    def test_two_days_loss(self):
        prices = [5, 1]
        self.assertEqual(max_profit(prices), 0)

    # ---------- Increasing / Decreasing ----------
    def test_increasing(self):
        prices = [1, 2, 3, 4, 5]
        self.assertEqual(max_profit(prices), 4)

    def test_decreasing(self):
        prices = [5, 4, 3, 2, 1]
        self.assertEqual(max_profit(prices), 0)

    # ---------- Repeated Values ----------
    def test_all_same(self):
        prices = [3, 3, 3, 3]
        self.assertEqual(max_profit(prices), 0)

    def test_duplicate_prices(self):
        prices = [2, 2, 5, 5, 1, 1]
        self.assertEqual(max_profit(prices), 3)

    # ---------- Complex Cases ----------
    def test_profit_in_middle(self):
        prices = [8, 4, 2, 6, 1, 3]
        self.assertEqual(max_profit(prices), 4)

    def test_multiple_fluctuations(self):
        prices = [3, 2, 6, 5, 0, 3]
        self.assertEqual(max_profit(prices), 4)

    def test_zero_price(self):
        prices = [0, 4, 2, 6]
        self.assertEqual(max_profit(prices), 6)

    # ---------- Indices ----------
    def test_indices(self):
        prices = [7, 1, 5, 3, 6, 4]
        self.assertEqual(
            max_profit_with_indices(prices),
            (5, 1, 4)
        )

    def test_indices_no_profit(self):
        prices = [7, 6, 5, 4]
        self.assertEqual(
            max_profit_with_indices(prices),
            (0, -1, -1)
        )

    # ---------- Random Comparison ----------
    def test_random_compare(self):
        for _ in range(100):
            n = random.randint(2, 30)
            prices = [random.randint(0, 100) for _ in range(n)]

            expected = max_profit_brute_force(prices)

            self.assertEqual(max_profit(prices), expected)
            self.assertEqual(max_profit_kadane_style(prices), expected)

            profit, buy, sell = max_profit_with_indices(prices)

            self.assertEqual(profit, expected)

            if profit == 0:
                self.assertEqual((buy, sell), (-1, -1))
            else:
                self.assertTrue(0 <= buy < sell < len(prices))
                self.assertEqual(prices[sell] - prices[buy], profit)


if __name__ == "__main__":
    unittest.main()