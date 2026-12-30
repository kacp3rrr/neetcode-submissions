# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # LCA is the sole point wherein p is in one subtree, q is in another. the nodes after it will
        # not contain, so we find the first point where we cant find both from a recursive traversal
        # and return the point previous
        
        def hasEither(node):
            if not node:
                return None
            if node.val == p.val or node.val == q.val:
                return node
            
            leftHas, rightHas = hasEither(node.left), hasEither(node.right)
            if leftHas and rightHas:
                return node
            elif leftHas:
                return leftHas
            elif rightHas:
                return rightHas
            else:
                return None
        return hasEither(root) 

