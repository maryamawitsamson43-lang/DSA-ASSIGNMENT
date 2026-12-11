class Solution(object):
    def maxOperations(self, nums, k):
        seen={}
        count=0
        for i in nums:
            if(seen.get(i) and seen.get(i)>0):
                count=count+1
                seen[i] =seen[i]- 1
            else:
                seen[k-i]= seen.get((k-i), 0) + 1
        return count
