# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        que = []
        que.append(root)
        ans  = []
        c=0
        while que:
            r = []
         
            for i in range(len(que)):
                n = que.pop(0)
                r.append(n.val)
                         
                if n.left:
                    que.append(n.left)
                if n.right:
                    que.append(n.right)
            
            c+=1
        return c

