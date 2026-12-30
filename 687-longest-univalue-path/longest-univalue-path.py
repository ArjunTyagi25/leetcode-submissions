# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestUnivaluePath(self, root: TreeNode | None) -> int:
        self.res = 0
        def rec(node):
            if not node:
                return 0

            left_path = rec(node.left)
            right_path = rec(node.right)
            left_ext, right_ext = 0, 0

            if node.left and node.left.val == node.val:
                left_ext = 1 + left_path
            if node.right and node.right.val == node.val:
                right_ext = 1 + right_path
            self.res = max(self.res, left_ext + right_ext)

            return max(left_ext, right_ext)

        rec(root)
        return self.res