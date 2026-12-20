class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        #subarry two loops
        total = 0
        for i in range(len(nums)):
            mini = maxi = nums[i]
            for j in range(i,len(nums)):
                # subarry = nums[i:j+1]
                mini = min(mini,nums[j])
                maxi = max(maxi,nums[j])
                total+=mini - maxi
        return -(total)