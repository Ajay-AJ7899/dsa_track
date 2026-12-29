class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxl=0
        maxf=0
        left =0
        hash={}
        for r in range(len(s)):
            hash[s[r]]=hash.get(s[r],0)+1
            maxf=max(maxf,hash[s[r]])
            if k+maxf<r-left+1:
                hash[s[left]]-=1
                left+=1
            maxl= max(maxl,r-left+1)
        return maxl