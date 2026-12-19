# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        def preorder(root):
            if not root:
                return
            r.append(root.val)
            preorder(root.left)
            preorder(root.right)
            
        r =[]
        preorder(root)
        return r