class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) < 3:
            if len(nums) == 0:
                return 0
            elif len(nums) == 1:
                return nums[0]
            elif len(nums) == 2:
                max(nums[0],nums[1])
            

        memo = {}
        
        def myRob(i,mini):
            if i == mini:
                return nums[mini]
            elif i == mini+1:
                return max(nums[mini],nums[mini+1])
            
            if i in memo:
                pass
            else:
                memo[i] = max(myRob(i-1,mini),myRob(i-2,mini)+nums[i])
            return memo[i]


        memo = {}
        first = myRob(i=len(nums)-2,mini=0)
        memo = {}
        second = myRob(i=len(nums)-1,mini=1)
        return max(first,second)