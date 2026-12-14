# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        postorder_map={val:idx for idx,val in enumerate(postorder)}
        self.post_idx=len(postorder)-1
        def helper(left,right):
            if left>right:
                return None
            root_val=postorder[self.post_idx]
            self.post_idx-=1

            root=TreeNode(root_val)
            mid=inorder[root_val]
            
            root.left=helper(left,mid-1)
            root.right=helper(mid+1,right)
            return root
            
        return helper(0,len(postorder)-1)
        