class Solution(object):
    def findCircleNum(self, isConnected):
        vis=[0]*len(isConnected)
        def dfs(i):
            for j in range(len(isConnected[i])):
                if(isConnected[i][j]==1 and vis[j]!=1):
                    vis[j]=1
                    dfs(j)
        c=0
        for i in range(len(isConnected)):
            if(vis[i]!=1):
                c+=1
                vis[i]=1
                dfs(i)
        return c
