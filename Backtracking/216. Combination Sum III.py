class Solution(object):
    def combinationSum3(self, k, n):
        if(9*k<n or n<2):
            return []
        res=[]
        def helper(sum,cur,index):
            if(sum==n and k==len(cur)):
                res.append(cur)
                return
            elif(sum>n or k<len(cur)):
                return
            elif(sum<n and k==len(cur)):
                
                return
           
            for i in range(index,10):
                helper(sum+i,cur+[i],i+1)
        helper(0,[],1)
        return res
