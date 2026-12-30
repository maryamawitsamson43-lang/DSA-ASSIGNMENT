# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rightSideView(self, root):
        queue=[root]
        res=[]
        level=[]
        while queue and root is not None:
            for node in queue:
                if(node.left):
                    level.append(node.left)
                if(node.right):
                    level.append(node.right)
            res.append(queue[-1].val)
            queue=level
            
            level=[]
        return res
