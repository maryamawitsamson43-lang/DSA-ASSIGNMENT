# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    
   

    def deleteNode(self, root, key):
        if(not root):
            return None
        if(root.val>key):
            root.left=self.deleteNode(root.left,key)
        elif(root.val<key):
            root.right=self.deleteNode(root.right,key)
        else:
            if(not root.left):
                return root.right
            if(not root.right):
                return root.left
            temp=root.left
           
            while temp.right:
                temp=temp.right
        

            root.val=temp.val
            root.left=self.deleteNode(root.left,temp.val)
        return root
