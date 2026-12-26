class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        def rob2(i):
            if i == 0:
                return nums[0]
            if i == 1:
                return max(nums[0],nums[1])

            if i in memo:
                pass
            else:
                memo[i] = max(rob2(i-1),rob2(i-2)+nums[i])

            return memo[i] 

        return rob2(len(nums)-1)