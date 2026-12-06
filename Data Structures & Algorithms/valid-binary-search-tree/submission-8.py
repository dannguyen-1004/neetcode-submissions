# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root, minNum, maxNum):
        if root is None:
            return True
        
        if root.val <= minNum or root.val >= maxNum:
            return False
        
        return True and self.helper(root.left, minNum, root.val) and self.helper(root.right, root.val, maxNum)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
    
        return self.helper(root, float("-inf"), float("inf"))
    
        