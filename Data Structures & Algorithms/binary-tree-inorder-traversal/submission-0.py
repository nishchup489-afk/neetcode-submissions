# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:


        dfs_list = []
        if not root:
            return []

        def dfs(root):
            if root is None:
                return []
            dfs(root.left )
            dfs_list.append(root.val)
            dfs(root.right)

        dfs(root)

        return dfs_list



        