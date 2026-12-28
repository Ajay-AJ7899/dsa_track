class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        left = 0
        maxi = 0
        sumi = 0
        n = len(cardPoints)
        total = sum(cardPoints)
        if n==k:
            return total
        for r in range(n):
            sumi+= cardPoints[r]
            if r -left+1==n-k: # so we get the remaining test case 1 -> 7-4 = 3 we needed k
                #full aytu
                maxi = max(total-sumi,maxi) #toatl -sumi gives us the remaming k sum
                sumi-=cardPoints[left]
                left+=1
        return maxi
