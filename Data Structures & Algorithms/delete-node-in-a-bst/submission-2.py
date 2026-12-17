# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def find_min(root ):
            while root.left is not None:
                root = root.left
            return root 

        
        def delete(root , key ):
            if root is None:
                return None

            if key < root.val:
                root.left = delete(root.left , key)
            elif key > root.val:
                root.right = delete(root.right , key)
            else:
                if root.left is None:
                    return root.right
                if root.right is None:
                    return root.left 

                successor = find_min(root.right)
                root.val = successor.val 
                root.right = delete(root.right , successor.val)

            return root 

        
        return delete(root , key)