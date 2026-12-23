# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0

        if not root:
            return 0

        def heightmax(node):
            left = 0
            right = 0
            if node.left:
                left = heightmax(node.left)
            if node.right:
                right = heightmax(node.right)

            self.res = max(self.res,left + right)

            return 1 + max(left,right)

        heightmax(root)
        return self.res

        
        