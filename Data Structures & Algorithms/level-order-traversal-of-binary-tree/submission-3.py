# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:
            return res
        
        queue = deque()
        queue.append(root)

        while(queue):
            level = len(queue)
            level_arr = []
            for i in range(len(queue)):
                node = queue.popleft()
                if node:
                    level_arr.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
            if level_arr:
                res.append(level_arr)

        return res
        