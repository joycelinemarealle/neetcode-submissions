# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        #edge cases
        if not root or not p or not q:
            return None
        
        curr = root

        while curr:
            #check for right subtree
            if p.val > curr.val and q.val > curr.val:
                curr = curr.right

            elif p.val < curr.val and q.val < curr.val:
                curr = curr.left

            else:
                return curr

        #when we have a split where p and q different branches then lowest comm lowestCommonAncestor
        #BST left always smaller than node, right always greater than node
        #check p and q > curret node right tress
        #check pq < node focus on left tree
        #if not return the node
        #edge if no t root or not p+q
        #continue checking as long as there are nodes
        