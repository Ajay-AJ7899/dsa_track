class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        #add two so the it need to be greater than third 
        nums.sort()
        count = 0
        n = len(nums)
        # use i and two pointer approach
        for i in range(n-1,1,-1):
            #i to last
            left = 0
            right = i-1
            while left < right :
                if nums[left]+nums[right]>nums[i]:
                    count +=right -left #under it all satisifies condition as sorted
                    right -=1 #decrement right 
                else: #if condition fail - need to increment so 
                    left +=1 
        return count 



