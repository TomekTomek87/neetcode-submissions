class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        memo = {0: nums[0],
                1: max(nums[0],nums[1])}
        def rob2(i):
            if i in memo:
                pass
            else:
                memo[i] = max(rob2(i-1),rob2(i-2)+nums[i])

            return memo[i]

        return rob2(len(nums)-1)