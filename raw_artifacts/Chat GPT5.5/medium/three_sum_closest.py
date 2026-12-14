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
                    # 如果正好等于target，直接返回
                    return curr_sum

        return result