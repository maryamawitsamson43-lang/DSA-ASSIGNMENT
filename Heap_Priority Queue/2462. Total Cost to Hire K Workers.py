class Solution(object):
    def totalCost(self, costs, k, candidates):
        heap=[]
        first=0
        for i in range(candidates):
            heapq.heappush(heap,(costs[i],i))
            first=i
        back=max(first+1,len(costs)-candidates)
        for i in range(back,len(costs)):
            heapq.heappush(heap,(costs[i],i))
        total=0
        while k>0:
            cost,i=heapq.heappop(heap)
            total+=cost
            if(first <back-1 and i<=first):
                first+=1
                heapq.heappush(heap,(costs[first],first))
            elif(first <back-1 and i>=back):
                back-=1
                heapq.heappush(heap,(costs[back],back))
            k-=1
        return total
