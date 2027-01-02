class Solution(object):
    def minEatingSpeed(self, piles, h):
        ans=None
        lowest=1
        highest=max(piles)
        while lowest<=highest:
            mid=(lowest+highest)//2
            total=0
            for i in piles:
                total += (i+mid-1)//mid
            if(total<=h):
                ans=mid
                highest=mid-1
            else:lowest=mid+1
        return ans
