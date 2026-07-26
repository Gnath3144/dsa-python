class ListNode:
    def __init__(self, val=0, next_node=None):
        self.val = val
        self.next = next_node

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class DSASolutions:
    def reverse_list(self, head: ListNode) -> ListNode:
        prev = None
        curr = head
        while curr:
            next_temp = curr.next
            curr.next = prev
            prev = curr
            curr = next_temp
        return prev

    def has_path_sum(self, root: TreeNode, target_sum: int) -> bool:
        if not root:
            return False
        if not root.left and not root.right:
            return root.val == target_sum
        return (self.has_path_sum(root.left, target_sum - root.val) or
                self.has_path_sum(root.right, target_sum - root.val))

    def knapsack_01(self, weights, values, capacity):
        n = len(weights)
        dp = [[0] * (capacity + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            for w in range(1, capacity + 1):
                if weights[i-1] <= w:
                    dp[i][w] = max(values[i-1] + dp[i-1][w-weights[i-1]], dp[i-1][w])
                else:
                    dp[i][w] = dp[i-1][w]
        return dp[n][capacity]
