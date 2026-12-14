# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        postorder_map={val:idx for idx,val in enumerate(postorder)}
        self.post_idx=0
        def helper(left,right):
            if left>right:
                return None
            mid_val=postorder[self.post_idx]
            self.post_idx+=1
            mid=TreeNode(mid_val)
            
            root.left=helper(left,mid-1)
            root.right=helper(mid+1,right)
            return root
        return helper(0,len(postorder)-1)
        