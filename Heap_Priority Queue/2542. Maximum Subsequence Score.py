class Solution(object):
    def maxScore(self, nums1, nums2, k):
        pairs=[]
        for i in range(len(nums1)):
            pairs.append((nums1[i],nums2[i]))
        pairs.sort(key= lambda x :x[1],reverse=True)
        heap=[]
        curr=0
        max_sum=0
        for num,small in pairs:
            heapq.heappush(heap,num)
            curr=curr+num
            if(len(heap)>k):
                
                curr=curr-heapq.heappop(heap)
            if(len(heap)==k):
                max_sum=max(max_sum,curr*small)
        return max_sum
