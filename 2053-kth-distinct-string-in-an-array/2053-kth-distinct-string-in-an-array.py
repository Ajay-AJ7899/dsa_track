class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hash = {}
        ar1=[]
        for i in arr:
            hash[i]=hash.get(i,0)+1
        for i in arr:
            if hash[i]==1:
              ar1.append(i)
        if len(ar1)>=k:
            return ar1[k-1] 
        return ""