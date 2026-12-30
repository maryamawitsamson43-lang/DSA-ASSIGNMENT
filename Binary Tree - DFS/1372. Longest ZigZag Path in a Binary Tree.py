# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def longestZigZag(self, root):
        self.path=0
        def dfs(r,left,curr):
            if(not r):
                return
            
            self.path=max(self.path,curr)
            if left:
                dfs(r.right,False,curr+1)
                dfs(r.left,True,1)
            else:
                dfs(r.left,True,curr+1)
                dfs(r.right,False,1)
        


        dfs(root.left,True,1)
        dfs(root.right,False,1)
        return self.path
