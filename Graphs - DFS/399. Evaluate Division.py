class Solution(object):
    def calcEquation(self, equations, values, queries):
        graph={}
        for i,v in enumerate(values):
            n,d=equations[i]
            if n not in graph:
                graph[n] = {}
            if d not in graph:
                graph[d] = {}
            graph[n][d]=v
            graph[d][n]=1/v
        def dfs(node,target,curr,vis):
            if node not in graph or target not in graph:
                return -1
            if node==target:
                return 1
            if target in graph[node]:
                return curr*graph[node][target]
            vis.add(node)
            for i in graph[node]:
                if i not in vis:
                    res=dfs(i,target,curr*graph[node][i],vis)
                    if(res!=-1):
                        return res
            return -1
        output=[]
        for n,d in queries:
                output.append(dfs(n,d,1,set()))
        return output
