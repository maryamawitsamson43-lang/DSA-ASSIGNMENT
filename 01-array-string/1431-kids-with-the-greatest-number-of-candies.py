class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        max_val=max(candies)
        res=[]
        for i in range(len(candies)):
            if(candies[i]+extraCandies>=max_val):
                res.append(True)
            else:
                res.append(False)
        return res

        
