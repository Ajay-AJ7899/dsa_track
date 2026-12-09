class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        n = len(nums)
        for i in range(n-2):
            #remove duplicates of i 
            if i>0 and nums[i]==nums[i-1]:
                continue
            left = i+1
            right = n-1
            while left <right: 
                summ = nums[i]+nums[left]+nums[right]
                if summ <0:
                    left +=1
                elif summ>0:
                    right -=1
                else:
                    res.append([nums[i],nums[left],nums[right]])
                    while left <right and nums[left]==nums[left+1]: left +=1
                    while left < right and nums[right]==nums[right-1]:right -=1
                    left +=1
                    right -=1
        return res


        # for i in range(n):
        #     for j in range(i + 1, n):
        #         for k in range(j + 1, n):
        #             if nums[i] + nums[j] + nums[k] == 0:
        #                 triplet = [nums[i], nums[j], nums[k]]
        #                 if triplet not in res:
        #                     res.append(triplet)
