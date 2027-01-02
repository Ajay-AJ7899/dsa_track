class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n-3):
            if i>0 and nums[i]==nums[i-1]: # to continue with the duplicates
                continue
            fix1 = nums[i]
            for j in range(i+1,n-2):
                if j > i+1 and nums[j]==nums[j-1]:
                    continue
                fix2 = nums[j]
                left = j+1
                right = n-1
                while left< right: # two pointers
                    t = fix1+fix2+nums[left]+nums[right]
                    if t== target:
                        res.append([fix1,fix2,nums[left],nums[right]])
                        left+=1
                        right -=1
                        while left < right and nums[left]==nums[left-1]: # remove duplicates 
                            left +=1
                        while left < right and nums[right] == nums[right+1]:
                            right -=1
                    elif t < target:
                        left +=1
                    else:
                        right -=1
        return res
