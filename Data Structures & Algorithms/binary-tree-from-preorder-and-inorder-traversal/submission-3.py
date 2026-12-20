class Solution:
    def buildTree(
        self, preorder: list[int], inorder: list[int]
    ) -> TreeNode | None:
        inorder_indices = {val: idx for idx, val in enumerate(inorder)}

        def build(pre_start: int, in_start: int, in_end: int) -> TreeNode | None:
            if in_start == in_end:
                return None

            root_value = preorder[pre_start]
            mid = inorder_indices[root_value]
            left_size = mid - in_start

            root = TreeNode(root_value)
            root.left = build(pre_start + 1, in_start, mid)
            root.right = build(pre_start + 1 + left_size, mid + 1, in_end)
            return root

        return build(0, 0, len(inorder))