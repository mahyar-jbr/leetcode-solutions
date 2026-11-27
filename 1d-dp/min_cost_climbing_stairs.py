# 746. Min Cost Climbing Stairs
# Time: O(n) | Space: O(1) (reuses the input list)
# Bottom-up DP from the top. Append 0 for the floor above the last step.
# Each cost[i] becomes its own cost plus the cheaper of the next two steps,
# i.e. the cheapest way to reach the top from step i. You can start on
# step 0 or 1, so the answer is the smaller of those two.

class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        cost.append(0)

        for i in range(len(cost) - 3, -1, -1):
            cost[i] += min(cost[i + 1], cost[i + 2])

        return min(cost[0], cost[1])