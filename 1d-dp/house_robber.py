# 198. House Robber
# Time: O(n) | Space: O(1)
# At each house, either rob it (its value + best total up to two houses
# back) or skip it (best total up to the previous house). Take the max.
# rob1 = best up to i-2, rob2 = best up to i-1; shift both forward each step.

class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        rob1, rob2 = 0, 0

        for n in nums:
            temp = max(rob1 + n, rob2)
            rob1 = rob2
            rob2 = temp

        return rob2