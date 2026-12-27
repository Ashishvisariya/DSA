class Solution(object):
    def isSameTree(self, tree1, tree2):
        """
        :type tree1: Optional[TreeNode]
        :type tree2: Optional[TreeNode]
        :rtype: bool
        """
        def trees_match(node1, node2):
            if node1 is None and node2 is None:
                return True
            if node1 is None or node2 is None:
                return False
            if node1.val != node2.val:
                return False

            left_matches = trees_match(node1.left, node2.left)
            right_matches = trees_match(node1.right, node2.right)
            return left_matches and right_matches

        return trees_match(tree1, tree2)