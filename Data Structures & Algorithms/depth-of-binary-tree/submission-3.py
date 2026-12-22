# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        # # Iterative DFS
        # put in stack ,then as you go through each level 
        # track the max depth

        if not root:
            return 0
        res = 0
        stack = [[root,1]]

        while stack:
            node,level = stack.pop()

            # if node exists ,get max level and add left and right
            # null nodes will not do anything

            if node:
                res = max(res,level)
                stack.append([node.left,level + 1])
                stack.append([node.right,level + 1])


        return res