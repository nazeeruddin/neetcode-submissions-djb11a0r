class Solution:  
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else: 
            return False 
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(node, subRoot):
            if not node:
                return False
            if self.isSameTree(node, subRoot):
                return True
            return dfs(node.left, subRoot) or dfs(node.right, subRoot)
        return dfs(root, subRoot)