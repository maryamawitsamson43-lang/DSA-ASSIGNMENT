# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def helper(self,root,level):
            if root:
               self.level[level]= self.level.get(level,0)+root.val
               self.helper(root.left,level+1)
               self.helper(root.right,level+1)
    def maxLevelSum(self, root):
        
        self.level={}
        self.helper(root,1)
        return sorted(self.level.items(),key=lambda x:x[1],reverse=True)[0][0]
        
