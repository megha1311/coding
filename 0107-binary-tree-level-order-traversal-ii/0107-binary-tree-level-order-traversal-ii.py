# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return[]
        que = []
        que.append(root)
        ans  = []
        while que:
            r = []
            for i in range(len(que)):
                n = que.pop(0)
                r.append(n.val)
                         
                if n.left:
                    que.append(n.left)
                if n.right:
                    que.append(n.right)
            ans.append(r)
        ans.reverse()
        return ans

