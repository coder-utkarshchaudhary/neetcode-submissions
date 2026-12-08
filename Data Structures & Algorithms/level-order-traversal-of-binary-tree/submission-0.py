# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        if not root.left and not root.right:
            return [[root.val]]

        ans = []
        q = deque([root])
        level=0
        while q:
            l_t = []
            for i in range(len(q)):
                curr = q.popleft()
                l_t.append(curr.val)
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            ans.append(l_t)
        
        return ans