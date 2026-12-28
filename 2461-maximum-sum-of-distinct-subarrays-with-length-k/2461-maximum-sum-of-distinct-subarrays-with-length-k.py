class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        #sliding window 
        count= {} # to track of distinct numbers
        maxi = 0
        left = 0
        sumi = 0
        for right in range(len(nums)):
            sumi += nums[right]
            count[nums[right]]=count.get(nums[right],0)+1
            if right -left+1 == k: #window is full
                if len(count)==k:
                    maxi = max(maxi,sumi)
                sumi-=nums[left]#remove from left
                count[nums[left]]-=1
                if count[nums[left]]==0:
                    del count[nums[left]]
                left+=1
        return maxi